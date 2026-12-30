# Whole endoscope with three relays, 19 pieces of glass or plastic, 110 degrees

- lens: US6853485B2/embodiment-16
- source: US6853485B2
- example: Embodiment 16, table 16 in text.md
- type: endoscope objective
- elements: 19
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.174
- numerical_aperture: 0.055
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
- Aperture: 0.459 mm diameter at the stop.
- Field: object heights up to 13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.536 / 55.7 | COC |
| 2 | 0.53 | 0.4 | air |  |
| 3 | infinity | 2 | 1.8126 / 25.2 | SF6 |
| 4 | infinity | 1 | 1.8126 / 25.2 | SF6 |
| 5 | infinity | 1.3 | 1.536 / 55.7 | COC |
| 6 | -1.2 | 2.4 | air |  |
| 7 | infinity | 4.2 | 1.8126 / 25.2 | SF6 |
| 8 | infinity | 2.8 | 1.8126 / 25.2 | SF6 |
| 9 | infinity | 0.3 | air |  |
| 10 | 3.7 | 1.5 | 1.536 / 55.7 | COC, asphere |
| 11 | infinity | 29.2 | 1.7762 / 49.3 | LAH66 |
| 12 | infinity | 1.5 | 1.595 / 30.9 | polystyrene |
| 13 | 3.12 | 1.5 | 1.536 / 55.7 | COC |
| 14 | -4.31 | 0.5 | air | asphere |
| 15 | infinity | 29.2 | 1.7762 / 49.3 | LAH66 |
| 16 | infinity | 1.5 | 1.536 / 55.7 | COC |
| 17 | -5.12 | 2.3 | air | asphere |
| 18 | infinity | 2.2 | air |  |
| 19 | infinity | 25 | 1.8126 / 25.2 | SF6 |
| 20 | infinity | 0.3 | air |  |
| 21 | 4.47 | 1.5 | 1.536 / 55.7 | COC, asphere |
| 22 | infinity | 19.6 | 1.7762 / 49.3 | LAH66 |
| 23 | infinity | 2.3 | air |  |
| 24 | infinity | 2.2 | air |  |
| 25 | 3.42 | 1.5 | 1.536 / 55.7 | COC, asphere |
| 26 | infinity | 25 | 1.8126 / 25.2 | SF6 |
| 27 | infinity | 1.5 | 1.536 / 55.7 | COC |
| 28 | -5.12 | 0.3 | air | asphere |
| 29 | infinity | 25 | 1.8126 / 25.2 | SF6 |
| 30 | infinity | 5.52 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 10 | -0.3 |
| 14 | -3.45 |
| 17 | -4.3 |
| 21 | 1.08 |
| 25 | -7.2 |
| 28 | -1.8 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.626 | mm | 0.02 | printed | EFL |
| bf | image distance |  | 5.52 | mm | 0.35 | printed | TH of the last surface |
| m | magnification |  | 0.174 |  | 0.004 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The table of indexes prints three decimals. The indexes of LAH 53, LAH 51 and TIH 6 are taken from
  the glass catalogs with one more decimal, and those of the other glasses from US5633754A of the
  same family. They agree with the printed ones.
- The aperture is the diameter of the pupil plane inside the prism in the table.
- Total field of view 110 degrees, numerical aperture 0.055 at the image (Table 20).
- The printed image distance is some tenths of a mm off the paraxial one. It is a compromise for the
  curved field, on a system about 195 mm long.
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
