# Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-15
- source: US5786944A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 234
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 82 to 234 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.535 | 9.08 | 29.027038 |
| 2 | 138 | 5.6 | not given | 23.685 | 4.579 | 48.790982 |
| 3 | 234 | 5.8 | not given | 28.473 | 1 | 95.258294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.993 | 5.48 | 1.805 / 40.97 | element 1 |
| 2 | 100.363 | 6.4 | air |  |
| 3 | 24.493 | 7 | 1.48749 / 70.44 | element 2 |
| 4 | 192.356 | 0.1 | air |  |
| 5 | 177.167 | 1.3 | 1.70055 / 30.11 | element 3 |
| 6 | 20.018 | d6 | air |  |
| 7 | -31.209 | 0.9 | 1.85 / 40.04 | element 4, asphere |
| 8 | 101.241 | 3.03 | air |  |
| 9 | -328.159 | 4.06 | 1.48749 / 70.44 | element 5 |
| 10 | -15.566 | 1.95 | air |  |
| 11 | 44.887 | 3.76 | 1.48749 / 70.44 | element 6 |
| 12 | -22.013 | 0.1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -34.985 | 0.75 | 1.85 / 40.04 | element 7, asphere |
| 15 | 27.438 | 2 | air |  |
| 16 | -40.087 | 0.75 | 1.805 / 40.97 | element 8 |
| 17 | 103.884 | 0.1 | air | asphere |
| 18 | 95.499 | 2.57 | 1.7985 / 22.6 | element 9 |
| 19 | -26.962 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.1722E-05 | -1.6007E-07 | 8.0476E-10 | -5.6202E-12 | 4.7071E-15 |
| 14 | 0 | -3.2203E-05 | 6.3012E-07 | -1.5013E-08 | 1.8658E-10 | -9.024E-13 |
| 17 | 0 | -4.8594E-05 | 5.7978E-07 | -1.436E-08 | 1.7839E-10 | -8.5458E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- In the table the glass N3 and the variable space stand one row too high. They belong to d5 and d6:
  only so the printed focal lengths and the printed lengths of the lens follow.
