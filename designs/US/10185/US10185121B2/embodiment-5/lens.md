# Miniature camera lens, 4 elements, 1.065 mm, f/2.03

- lens: US10185121B2/embodiment-5
- source: US10185121B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.065
- f_number: 2.03
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.065 mm at
f/2.03, with a half field of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.012 | air | stop |
| 2 | 1.209337691 | 0.352 | 1.545 / 55.96 | element 1, asphere |
| 3 | -0.835612099 | -0.098 | air | asphere |
| 4 | infinity | 0.194 | air |  |
| 5 | -0.552578628 | 0.185 | 1.642 / 22.46 | element 2, asphere |
| 6 | -2.284668264 | 0.025 | air | asphere |
| 7 | -0.733142374 | 0.251 | 1.545 / 55.96 | element 3, asphere |
| 8 | -0.341525655 | 0.025 | air | asphere |
| 9 | 0.55353551 | 0.2 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.341899552 | 0.251 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -157.151 | 1.063654E+01 | -5.927674E+02 | 2.915002E+04 | -1.097066E+06 | 2.857065E+07 | -4.940261E+08 | 5.385417E+09 |
| 3 | 1.117142 | -3.553512E+00 | -1.477575E+01 | 6.350062E+02 | -9.902349E+03 | 9.376817E+04 | -5.999867E+05 | 1.766116E+06 |
| 5 | 0.4478974 | -1.198385E+01 | 1.756887E+02 | -3.167006E+03 | 4.943407E+04 | -2.879514E+05 | -2.284758E+06 | 4.279144E+07 |
| 6 | 14.41165 | -1.506102E+01 | 2.82615E+02 | -2.682782E+03 | 4.630282E+02 | 2.396452E+05 | -2.392839E+06 | 1.115125E+07 |
| 7 | -38.45446 | -1.501824E+01 | 4.771073E+02 | -7.479827E+03 | 6.96981E+04 | -4.312107E+05 | 1.847976E+06 | -5.34054E+06 |
| 8 | -1.167702 | 7.725051E+00 | -7.238098E+01 | 7.791394E+02 | -6.161901E+03 | 2.712685E+04 | -5.917218E+04 | 5.062822E+04 |
| 9 | -1.635223 | -1.524485E+00 | -2.717537E+00 | 3.981685E+01 | -2.578105E+02 | 7.409146E+02 | -9.144354E+02 | 3.180964E+02 |
| 10 | -5.080663 | -1.890913E-01 | 2.608551E+00 | -4.458892E+01 | 2.397539E+02 | -7.213233E+02 | 1.339162E+03 | -1.524256E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.342769E+10 | 8.990319E+10 |
| 3 | 0 | 0 |
| 5 | -2.314931E+08 | 4.534074E+08 |
| 6 | -2.639788E+07 | 2.573498E+07 |
| 7 | 9.321846E+06 | -7.33225E+06 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 9.750035E+02 | -2.692069E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06514 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.963 | mm | 0.0077 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.175 | mm | 0.0094 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.954 | mm | 0.00763 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.197 | mm | 0.0176 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -1.18478): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
