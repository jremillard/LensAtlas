# Whole endoscope with three relays, 13 pieces of glass or plastic, 110 degrees

- lens: US6853485B2/embodiment-14
- source: US6853485B2
- example: Embodiment 14, table 14 in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.156
- numerical_aperture: 0.061
- object_field_mm: 4.3
- wavelength_um: 0.5461
- reading: AI

## Description

A whole rigid endoscope: objective, field lens and relays, drawn up as one system instead of
separate parts that are each corrected. That needs far fewer and weaker curves. A strong negative
lens in front opens the field to 110 degrees. Behind it sits a glass block with the pupil in it,
where a prism can turn the view. Long glass rods fill the relays.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is as printed.

## System

- Object at a distance of 8.6 from surface 1.
- Stop: surface 4.
- Aperture: 0.552 mm diameter at the stop.
- Field: object heights up to 13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.771 / 72.2 | SAPPHIRE |
| 2 | 0.7 | 0.8 | air |  |
| 3 | infinity | 1.9 | 1.8108 / 40.9 | LAH53 |
| 4 | infinity | 0.6 | 1.8108 / 40.9 | LAH53 |
| 5 | infinity | 1.3 | 1.8108 / 40.9 | LAH53 |
| 6 | -1.73 | 3 | air |  |
| 7 | infinity | 3 | 1.8108 / 40.9 | LAH53 |
| 8 | infinity | 3.3 | 1.8108 / 40.9 | LAH53 |
| 9 | -4.8 | 0.3 | air |  |
| 10 | infinity | 31.5 | 1.8126 / 25.4 | TIH6 |
| 11 | infinity | 0.3 | air |  |
| 12 | 7.5 | 25.7 | 1.8108 / 40.9 | LAH53 |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 2 | air |  |
| 15 | 6.9 | 31.5 | 1.8108 / 40.9 | LAH53 |
| 16 | -6.9 | 0.4 | air |  |
| 17 | infinity | 21.9 | 1.8108 / 40.9 | LAH53 |
| 18 | infinity | 2 | air |  |
| 19 | infinity | 2 | air |  |
| 20 | 7.5 | 31.5 | 1.8108 / 40.9 | LAH53 |
| 21 | -6.1 | 0.4 | air |  |
| 22 | 21.4 | 1.5 | 1.670 / 48.4 | BAFN11 |
| 23 | -2.27 | 25.7 | 1.8126 / 25.4 | TIH6 |
| 24 | infinity | 2.1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.443 | mm | 0.02 | printed | EFL |
| bf | image distance |  | 2.1 | mm | 0.35 | printed | TH of the last surface |
| m | magnification |  | 0.156 |  | 0.004 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- Corrected misprint: the table has the glass TIH6 behind surface 18. That space lies on both sides
  of a pupil plane and is air in all similar examples. With air the printed focal length and image
  distance come out; with glass the image is 1.2 mm off.
- The table of indexes prints three decimals. The indexes of LAH 53, LAH 51 and TIH 6 are taken from
  the glass catalogs with one more decimal, and those of the other glasses from US5633754A of the
  same family. They agree with the printed ones.
- The aperture is the diameter of the pupil plane inside the prism in the table.
- Total field of view 110 degrees, numerical aperture 0.061 at the image (Table 20).
- The printed image distance is some tenths of a mm off the paraxial one. It is a compromise for the
  curved field, on a system about 195 mm long.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
