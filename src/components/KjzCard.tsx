import { Image, Linking, Pressable, StyleSheet, Text, View } from 'react-native';
import { KJZ_INSTAGRAM, KJZ_PLACES, mapsUrl } from '../lib/kjz';
import { colors, radius } from '../lib/theme';

/** Kartica koja se otvori kad se na karti dodirne oznaka Kaj Ja Znam. */
export function KjzCard({ id, onClose }: { id: string; onClose: () => void }) {
  const place = KJZ_PLACES.find((p) => p.id === id);
  if (!place) return null;
  return (
    <View style={styles.wrap}>
      <View style={styles.card}>
        <View style={styles.row}>
          <Image source={require('../../assets/logo.png')} style={styles.logo} />
          <View style={{ flex: 1 }}>
            <Text style={styles.kicker}>KAJ JA ZNAM kviz</Text>
            <Text style={styles.name}>{place.name}</Text>
            <Text style={styles.addr}>
              {place.address} · {place.district}
            </Text>
          </View>
        </View>
        <View style={styles.actions}>
          <Pressable style={styles.btn} onPress={() => Linking.openURL(mapsUrl(place))}>
            <Text style={styles.btnText}>Google Karte</Text>
          </Pressable>
          <Pressable style={[styles.btn, styles.btnAlt]} onPress={() => Linking.openURL(KJZ_INSTAGRAM)}>
            <Text style={[styles.btnText, { color: colors.primary }]}>Termini na Instagramu</Text>
          </Pressable>
        </View>
      </View>
      <Pressable onPress={onClose} style={styles.close} hitSlop={10}>
        <Text style={styles.closeText}>Zatvori</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { position: 'absolute', left: 12, right: 12, bottom: 16, gap: 6 },
  card: { backgroundColor: colors.card, borderRadius: radius.lg, padding: 14, gap: 12, borderWidth: 2, borderColor: colors.accent },
  row: { flexDirection: 'row', gap: 12, alignItems: 'center' },
  logo: { width: 48, height: 48, borderRadius: 11 },
  kicker: { fontSize: 11, fontWeight: '900', color: colors.primary, letterSpacing: 0.6 },
  name: { fontSize: 17, fontWeight: '800', color: colors.text },
  addr: { fontSize: 13, color: colors.muted },
  actions: { flexDirection: 'row', gap: 8 },
  btn: { flex: 1, backgroundColor: colors.primary, borderRadius: radius.md, paddingVertical: 10, alignItems: 'center' },
  btnAlt: { backgroundColor: colors.primarySoft },
  btnText: { color: '#fff', fontWeight: '700', fontSize: 13 },
  close: { alignSelf: 'center', backgroundColor: colors.card, borderRadius: radius.pill, paddingHorizontal: 14, paddingVertical: 6 },
  closeText: { color: colors.muted, fontWeight: '600' },
});
