// Lokacije kviza "Kaj Ja Znam" (KJZ) koje se na karti prikazuju posebnom oznakom.
// Koordinate: Google Karte (provjereno s korisnikom, siječanj 2027.).

export type KjzPlace = { id: string; name: string; address: string; district: string; lat: number; lng: number };

export const KJZ_INSTAGRAM = 'https://www.instagram.com/kjz_kviz/';

export const KJZ_PLACES: KjzPlace[] = [
  { id: 'varadero', name: 'Varadero Bar', address: 'Ozaljska ulica 8', district: 'Trešnjevka', lat: 45.7999098, lng: 15.9531165 },
  { id: 'casper', name: 'Caffe bar Casper', address: 'Trakošćanska ulica 3', district: 'Trešnjevka', lat: 45.8044554, lng: 15.9532224 },
  {
    id: 'metropolis',
    name: 'Metropolis Music & Billiards Club',
    address: 'Avenija Dubrovnik 10',
    district: 'Novi Zagreb',
    lat: 45.7770682,
    lng: 15.9749134,
  },
];

export function mapsUrl(p: KjzPlace) {
  return `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`${p.name}, ${p.address}, Zagreb`)}`;
}
