# Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.68 to 4.42

- lens: US6771433B2/embodiment-5
- source: US6771433B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.68 to 4.42
- half_field_deg: 39.2 to 15.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 5.97 to 16.88 mm at f/2.68 to 4.42, with a half field of 39.2 to 15.52 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.68 | 39.2 | 20.111 | 4.759 | 3.457 | 1.000072 |
| 2 | 10.05 | not given | not given | 8.93 | 10.445 | 3.056 | 1.000333 |
| 3 | 16.88 | 4.42 | 15.52 | 2.078 | 19.078 | 3.054 | 1.000002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.31 | 1.2 | 1.7433 / 49.22 | element 1 |
| 2 | 9.499 | 1.12 | air |  |
| 3 | 14.486 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 6.911 | 3.47 | air | asphere |
| 5 | 15.461 | 2.06 | 1.84666 / 23.78 | element 3 |
| 6 | 56.433 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.571 | 1.81 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 38.021 | 2.22 | air |  |
| 10 | 10.292 | 1 | 1.84666 / 23.78 | element 5 |
| 11 | 4.918 | 1.83 | 1.48749 / 70.44 | element 6 |
| 12 | 8.816 | 0.57 | air |  |
| 13 | 22 | 1.61 | 1.48749 / 70.44 | element 7 |
| 14 | -33.647 | d14 | air | asphere |
| 15 | 13.767 | 1.83 | 1.5168 / 64.2 | element 8, asphere |
| 16 | 39.444 | d16 | air |  |
| 17 | infinity | 3.33 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.502103E-04 | -8.45461E-06 | 3.87166E-07 | -2.37791E-08 | 4.86388E-10 | -3.79112E-18 | -1.62048E-18 | 1.32833E-15 |
| 8 | 0 | -9.80638E-05 | -3.44779E-07 | -4.47522E-08 | 8.3743E-10 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.83538E-04 | 6.09812E-07 | 3.7236E-07 | -1.70989E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -4.21513E-05 | 2.95947E-06 | -1.235E-07 | 2.32351E-09 | 0 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | 1.32833E-15 |
| 8 | 0 |
| 14 | 0 |
| 15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 and A16 of surface 4: 10^-18 as printed. Embodiment 4 of the patent, a similar lens, has
  10^-13, so this is probably a misprint.
- A10 of surface 8: the patent prints -8.37430 x 10^-10. The minus sign is wrong: with plus the rays
  on the axis meet within 0.0013 mm at every position, with minus within 0.011 mm at 16.88 mm.
  Similar lenses of the same company (US6829102B2, Embodiments 13 and 15) have plus.
