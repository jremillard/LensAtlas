# Zoom lens, 7 elements, 6.34 to 18.07 mm, f/2.2 to 4.23

- lens: US7626768B2/embodiment-24
- source: US7626768B2
- example: Embodiment 24, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.34 to 18.07
- f_number: 2.2 to 4.23
- half_field_deg: 36.49 to 14.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 6.34 to 18.07 mm at f/2.2 to 4.23, with
a half field of 36.49 to 14.22 degrees. The table gives 3 positions.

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
| 1 | 6.34 | 2.2 | 36.49 | 10.02 | 6.58 | 0.56 | 0.50963 |
| 2 | 10.7 | 2.96 | 23.175 | 4.53 | 7.54 | 3.05 | 0.494184 |
| 3 | 18.07 | 4.23 | 14.22 | 1.15 | 9.54 | 6.5 | 0.520854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.634 | 0.72 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 5.433 | 2.8 | air | asphere |
| 3 | 9.861 | 1.73 | 1.75211 / 25.05 | element 2 |
| 4 | 93.805 | 1.01 | air |  |
| 5 | -10.69 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | 111.312 | d6 | air |  |
| 7 | 6.352 | 1.92 | 1.694 / 56.3 | element 4, asphere |
| 8 | -15.491 | 0.1 | air | asphere |
| 9 | 11.532 | 0.75 | 1.94595 / 17.98 | element 5 |
| 10 | 6.104 | 1.94 | air |  |
| 11 | -10.969 | 1.05 | 1.51823 / 58.96 | element 6 |
| 12 | -6.223 | d12 | air |  |
| 13 | -15.663 | 1.2 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -368.432 | d14 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.83418E-04 | -3.76316E-05 | 1.8065E-06 | -3.87164E-08 | 3.27232E-10 |
| 2 | 0 | 9.08249E-05 | -4.08304E-05 | -1.54844E-07 | 9.31813E-08 | -3.03998E-09 |
| 7 | 0 | -5.88057E-04 | 2.34603E-07 | -2.12783E-07 | 1.84163E-08 | 0 |
| 8 | 0 | 7.26207E-04 | -5.68176E-06 | 2.14998E-07 | 1.28436E-08 | 0 |
| 13 | 0 | -4.43529E-03 | -2.56504E-04 | 3.59018E-05 | -2.61866E-06 | 2.56084E-08 |
| 14 | 0 | -4.41608E-03 | 1.47767E-05 | 3.81834E-06 | -2.85526E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | lens table of Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 18.07 | mm | 0.0723 | printed | lens table of Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
