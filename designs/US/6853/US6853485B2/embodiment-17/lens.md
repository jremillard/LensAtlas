# Whole endoscope with three relays, 13 pieces of glass or plastic, 110 degrees

- lens: US6853485B2/embodiment-17
- source: US6853485B2
- example: Embodiment 17, table 17 in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.164
- numerical_aperture: 0.059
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.6 from surface 1.
- Stop: surface 4.
- Aperture: 0.591 mm diameter at the stop.
- Field: object heights up to 13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.8126 / 25.4 | TIH6 |
| 2 | 0.65 | 0.8 | air |  |
| 3 | infinity | 1.8 | 1.8126 / 25.4 | TIH6 |
| 4 | infinity | 0.7 | 1.8126 / 25.4 | TIH6 |
| 5 | infinity | 1.5 | 1.7901 / 44.2 | LAH51 |
| 6 | -1.68 | 2.8 | air |  |
| 7 | infinity | 3 | 1.7901 / 44.2 | LAH51 |
| 8 | infinity | 5 | 1.7901 / 44.2 | LAH51 |
| 9 | -4.6 | 0.3 | air | asphere |
| 10 | infinity | 25.7 | 1.8126 / 25.4 | TIH6 |
| 11 | 3.47 | 1.2 | 1.6203 / 63.1 | PHM52 |
| 12 | -3.86 | 0.3 | air | asphere |
| 13 | infinity | 21.6 | 1.7901 / 44.2 | LAH51 |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 2.1 | air |  |
| 16 | 7.4 | 33.8 | 1.7901 / 44.2 | LAH51, asphere |
| 17 | infinity | 0.4 | air |  |
| 18 | 6.92 | 27.9 | 1.7901 / 44.2 | LAH51, asphere |
| 19 | infinity | 2.1 | air |  |
| 20 | infinity | 2 | air |  |
| 21 | 7.4 | 29.4 | 1.7901 / 44.2 | LAH51, asphere |
| 22 | -7.7 | 0.4 | air | asphere |
| 23 | infinity | 27.9 | 1.7901 / 44.2 | LAH51 |
| 24 | infinity | 1.98 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 9 | 0.58 |
| 12 | 0.7 |
| 16 | -6.6 |
| 18 | -9.2 |
| 21 | -6.6 |
| 22 | 5.6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.509 | mm | 0.02 | printed | EFL |
| bf | image distance |  | 1.98 | mm | 0.35 | printed | TH of the last surface |
| m | magnification |  | 0.164 |  | 0.004 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The table of indexes prints three decimals. The indexes of LAH 53, LAH 51 and TIH 6 are taken from
  the glass catalogs with one more decimal, and those of the other glasses from US5633754A of the
  same family. They agree with the printed ones.
- The aperture is the diameter of the pupil plane inside the prism in the table.
- Total field of view 110 degrees, numerical aperture 0.059 at the image (Table 20).
- The printed image distance is some tenths of a mm off the paraxial one. It is a compromise for the
  curved field, on a system about 195 mm long.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
