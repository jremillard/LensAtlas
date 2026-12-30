# Zoom lens, 7 elements, 6.8 to 19.37 mm, f/1.96 to 3.55

- lens: US7626768B2/embodiment-23
- source: US7626768B2
- example: Embodiment 23, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.37
- f_number: 1.96 to 3.55
- half_field_deg: 34.6 to 13.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 5 aspheric surfaces. The focal length is 6.8 to 19.37 mm at f/1.96 to 3.55, with
a half field of 34.6 to 13.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.8 | 1.96 | 34.6 | 13.86 | 7.86 | 0.68 | 0.504515 |
| 2 | 11.48 | 2.57 | 21.415 | 6.06 | 8.79 | 3.62 | 0.498819 |
| 3 | 19.37 | 3.55 | 13.015 | 1.15 | 11.95 | 6.5 | 0.507855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.22 | 0.72 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 6.214 | 3.26 | air | asphere |
| 3 | 10.545 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 26.619 | 1.7 | air |  |
| 5 | -10.396 | 0.6 | 1.5924 / 68.3 | element 3 |
| 6 | -114.194 | d6 | air |  |
| 7 | 6.997 | 2.58 | 1.56907 / 71.3 | element 4, asphere |
| 8 | -15.232 | 1 | air | asphere |
| 9 | 15.438 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 6.905 | 2.1 | air |  |
| 11 | -44.097 | 1.55 | 1.48749 / 70.45 | element 6 |
| 12 | -7.771 | d12 | air |  |
| 13 | -7.917 | 0.8 | 1.5247 / 56.24 | element 7 |
| 14 | -12.408 | d14 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.42964E-04 | -4.04783E-05 | 1.26829E-06 | -1.90846E-08 | 1.16409E-10 |
| 2 | 0 | 5.52326E-04 | -3.65061E-05 | -2.2848E-07 | 4.86906E-08 | -1.01645E-09 |
| 7 | 0 | -4.0887E-04 | 3.39731E-08 | -1.70352E-08 | 2.20197E-10 | 0 |
| 8 | 0 | 5.61347E-04 | -2.7854E-06 | 9.62261E-08 | 0 | 0 |
| 14 | 0 | -1.90958E-04 | 3.43699E-05 | -5.10868E-06 | 3.20611E-07 | -7.42682E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 11.48 | mm | 0.0459 | printed | lens table of Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 19.37 | mm | 0.0775 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
