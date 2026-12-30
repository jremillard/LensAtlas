# Whole endoscope with three relays, 12 pieces of glass or plastic, 110 degrees

- lens: US6853485B2/embodiment-15
- source: US6853485B2
- example: Embodiment 15, table 15 in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.17
- numerical_aperture: 0.057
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
- Aperture: 0.611 mm diameter at the stop.
- Field: object heights up to 13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.7762 / 49.3 | LAH66 |
| 2 | 0.6 | 0.8 | air |  |
| 3 | infinity | 1.8 | 1.7762 / 49.3 | LAH66 |
| 4 | infinity | 0.7 | 1.7762 / 49.3 | LAH66 |
| 5 | infinity | 1 | 1.7762 / 49.3 | LAH66 |
| 6 | -1.6 | 2.9 | air |  |
| 7 | infinity | 3 | 1.7762 / 49.3 | LAH66 |
| 8 | infinity | 4 | 1.7762 / 49.3 | LAH66 |
| 9 | -4.6 | 0.3 | air |  |
| 10 | infinity | 31 | 1.8126 / 25.4 | TIH6 |
| 11 | 4.5 | 0.01 | air | asphere |
| 12 | 2.7 | 28 | 1.7762 / 49.3 | LAH66 |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 2.1 | air |  |
| 15 | 7.6 | 28 | 1.7762 / 49.3 | LAH66, asphere |
| 16 | infinity | 0.3 | air |  |
| 17 | 7.1 | 20.5 | 1.7762 / 49.3 | LAH66, asphere |
| 18 | infinity | 2 | air |  |
| 19 | infinity | 2 | air |  |
| 20 | 5.62 | 31 | 1.7762 / 49.3 | LAH66, asphere |
| 21 | -6.8 | 0.3 | air | asphere |
| 22 | infinity | 31 | 1.7762 / 49.3 | LAH66 |
| 23 | infinity | 1.97 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 11 | 5.3 |
| 15 | -2.7 |
| 17 | 11.3 |
| 20 | -1 |
| 21 | -10.7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.563 | mm | 0.02 | printed | EFL |
| bf | image distance |  | 1.97 | mm | 0.35 | printed | TH of the last surface |
| m | magnification |  | 0.17 |  | 0.004 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The table of indexes prints three decimals. The indexes of LAH 53, LAH 51 and TIH 6 are taken from
  the glass catalogs with one more decimal, and those of the other glasses from US5633754A of the
  same family. They agree with the printed ones.
- The aperture is the diameter of the pupil plane inside the prism in the table.
- Total field of view 110 degrees, numerical aperture 0.057 at the image (Table 20).
- The printed image distance is some tenths of a mm off the paraxial one. It is a compromise for the
  curved field, on a system about 195 mm long.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
