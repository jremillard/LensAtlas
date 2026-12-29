# Zoom lens, 8 elements, 28.83 to 83.185 mm, f/4.85 to 11.74

- lens: US6307684B1/embodiment-1
- source: US6307684B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.83 to 83.185
- f_number: 4.85 to 11.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 28.83 to 83.185 mm at f/4.85 to 11.74. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.83 | 4.85 | not given | 2.56 | 7.62 | 6.8 |
| 2 | 43.063 | 6.77 | not given | 5.98 | 4.22 | 17.08 |
| 3 | 83.185 | 11.74 | not given | 10.76 | 0.47 | 44.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.555 | 2.63 | 1.72 / 43.69 | element 1 |
| 2 | 37.062 | 1.12 | air |  |
| 3 | 42.992 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 16.991 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | -10.437 | 1.48 | 1.755 / 52.32 | element 3 |
| 7 | -30.788 | 0.2 | air |  |
| 8 | 20.108 | 2.41 | 1.48749 / 70.23 | element 4 |
| 9 | -20.108 | 0.36 | air |  |
| 10 | -78.803 | 2.88 | 1.56384 / 60.67 | element 5, asphere |
| 11 | -11.171 | d11 | air |  |
| 12 | -13.568 | 0.3 | 1.52288 / 52.52 | element 6, asphere |
| 13 | -16.864 | 2.38 | 1.71736 / 29.51 | element 7 |
| 14 | -12.445 | 1.6 | air |  |
| 15 | -9.75 | 1.28 | 1.72916 / 54.68 | element 8 |
| 16 | -148.857 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.311 | -3.27846E-04 | 1.20306E-05 | -1.48707E-06 | 6.31428E-08 |
| 12 | 1.739 | 2.58469E-04 | 2.95893E-06 | -4.46409E-08 | 9.03587E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.83 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 43.063 | mm | 0.172 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 83.185 | mm | 0.333 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The page with the formula of the asphere was not seen. K is taken as the usual conic constant:
  only then is the spherical aberration small at the long focal length.
