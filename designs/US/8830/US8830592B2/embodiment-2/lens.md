# Zoom lens, 12 elements, 16.48 to 29.1 mm, f/4.67 to 5.88

- lens: US8830592B2/embodiment-2
- source: US8830592B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 29.1
- f_number: 4.67 to 5.88
- half_field_deg: 53.47 to 36.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 12 elements and 2 aspheric surfaces. The focal length is 16.48 to
29.1 mm at f/4.67 to 5.88, with a half field of 53.47 to 36.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d21 |
|---|---|---|---|---|---|
| 1 | 16.48 | 4.67 | 53.47 | 22.83725 | 38.28354 |
| 2 | 24 | 5.39 | 41.61 | 7.48076 | 49.811043 |
| 3 | 29.1 | 5.88 | 36.17 | 1.5827 | 57.628904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6095 | 2 | 1.744429 / 49.52 | element 1, asphere |
| 2 | 10.4613 | 13.413 | air | asphere |
| 3 | -91.8404 | 2 | 1.816 / 46.63 | element 2 |
| 4 | 20.9975 | 5 | 1.60342 / 38.02 | element 3 |
| 5 | 46.4047 | 2 | air |  |
| 6 | 34.9634 | 4.5 | 1.71736 / 29.52 | element 4 |
| 7 | -145.3428 | d7 | air |  |
| 8 | 43.3884 | 1 | 1.788 / 47.38 | element 5 |
| 9 | 16.6939 | 3 | 1.49782 / 82.56 | element 6 |
| 10 | -179.2154 | 6.00001 | air |  |
| 11 | infinity | 0.7 | air | stop |
| 12 | 18.7726 | 3 | 1.5168 / 64.12 | element 7 |
| 13 | -48.4517 | 5.4164 | air |  |
| 14 | -24.9329 | 6 | 1.755 / 52.29 | element 8 |
| 15 | -43.6855 | 2 | air |  |
| 16 | -60.8893 | 1 | 1.755 / 52.29 | element 9 |
| 17 | 18.0968 | 5 | 1.51823 / 58.89 | element 10 |
| 18 | -17.6009 | 0.1 | air |  |
| 19 | 312.1189 | 5.5 | 1.49782 / 82.56 | element 11 |
| 20 | -12.3197 | 1 | 1.83481 / 42.72 | element 12 |
| 21 | -39.7672 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.03 | 2.51696E-06 | 1.97213E-09 | 9.53579E-13 | -4.10542E-15 | 0 |
| 2 | -0.699 | -5.11743E-06 | 2.38317E-08 | -4.7756E-10 | 3.04666E-12 | -4.34E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.28 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 53.47 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.81 | mm | 0.199 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.63 | mm | 0.231 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
