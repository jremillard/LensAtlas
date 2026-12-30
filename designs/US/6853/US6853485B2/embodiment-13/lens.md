# Whole endoscope with three relays, 13 pieces of glass or plastic, 110 degrees

- lens: US6853485B2/embodiment-13
- source: US6853485B2
- example: Embodiment 13, table 13 in text.md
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
| 3 | infinity | 1.9 | 1.8126 / 25.4 | TIH6 |
| 4 | infinity | 0.6 | 1.8126 / 25.4 | TIH6 |
| 5 | infinity | 0.8 | 1.8108 / 40.9 | LAH53 |
| 6 | -1.47 | 2.2 | air |  |
| 7 | infinity | 3 | 1.8108 / 40.9 | LAH53 |
| 8 | infinity | 2.85 | 1.8108 / 40.9 | LAH53 |
| 9 | -4 | 0.3 | air |  |
| 10 | infinity | 29.5 | 1.8126 / 25.4 | TIH6 |
| 11 | infinity | 0.3 | air |  |
| 12 | 7.57 | 27 | 1.8108 / 40.9 | LAH53 |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 2 | air |  |
| 15 | 7.57 | 32.7 | 1.8108 / 40.9 | LAH53 |
| 16 | -7.57 | 0.4 | air |  |
| 17 | 10.06 | 1.5 | 1.6203 / 63.1 | PHM52 |
| 18 | -2.76 | 27 | 1.8126 / 25.4 | TIH6 |
| 19 | -7 | 2 | air |  |
| 20 | infinity | 2 | air |  |
| 21 | infinity | 24 | 1.8108 / 40.9 | LAH53 |
| 22 | -7 | 0.4 | air |  |
| 23 | infinity | 29.5 | 1.8108 / 40.9 | LAH53 |
| 24 | infinity | 1.85 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.447 | mm | 0.02 | printed | EFL |
| bf | image distance |  | 1.85 | mm | 0.35 | printed | TH of the last surface |
| m | magnification |  | 0.156 |  | 0.004 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- Corrected misprint: the thickness behind surface 20 is printed as -2.000. The spaces in front of
  and behind that pupil plane are 2.000 each in the similar examples. With 2.000 the printed focal
  length and image distance come out; as printed the focal length is -3.07.
- The table of indexes prints three decimals. The indexes of LAH 53, LAH 51 and TIH 6 are taken from
  the glass catalogs with one more decimal, and those of the other glasses from US5633754A of the
  same family. They agree with the printed ones.
- The aperture is the diameter of the pupil plane inside the prism in the table.
- Total field of view 110 degrees, numerical aperture 0.061 at the image (Table 20).
- The printed image distance is some tenths of a mm off the paraxial one. It is a compromise for the
  curved field, on a system about 195 mm long.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
