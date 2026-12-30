# Zoom lens, 8 elements, 5.8 to 16.53 mm, f/1.96 to 3.79

- lens: US7626768B2/embodiment-16
- source: US7626768B2
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.53
- f_number: 1.96 to 3.79
- half_field_deg: 38.98 to 15.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 6 aspheric surfaces. The focal length is 5.8 to 16.53 mm at f/1.96 to 3.79, with
a half field of 38.98 to 15.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 1.96 | 38.98 | 9.69 | 2.33 | 0.44 | 0.49584 |
| 2 | 9.79 | 2.64 | 25.21 | 4.58 | 3.39 | 2.43 | 0.485799 |
| 3 | 16.53 | 3.79 | 15.46 | 1.43 | 5.17 | 5.36 | 0.477727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.033 | 0.72 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 7.946 | 1.6 | air | asphere |
| 3 | 18.082 | 1.51 | 1.9068 / 21.2 | element 2 |
| 4 | -124.335 | 0.67 | air |  |
| 5 | -15.65 | 0.6 | 1.713 / 53.93 | element 3 |
| 6 | 15.749 | d6 | air |  |
| 7 | 7.006 | 1.79 | 1.5168 / 64.2 | element 4 |
| 8 | -34.445 | 0.1 | air |  |
| 9 | 8.888 | 1.72 | 1.48749 / 70.45 | element 5, asphere |
| 10 | -25.459 | 0.76 | air | asphere |
| 11 | 94.713 | 0.6 | 1.94595 / 17.98 | element 6 |
| 12 | 10.602 | 3.53 | air |  |
| 13 | 7.168 | 1.42 | 1.5927 / 35.45 | element 7 |
| 14 | 42.718 | d14 | air |  |
| 15 | -85.497 | 1.5 | 1.5247 / 56.24 | element 8, asphere |
| 16 | 9.769 | d16 | air | asphere |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.67478E-04 | -2.29069E-05 | 4.18462E-07 | -3.71746E-09 | 1.75344E-11 |
| 2 | 0 | 7.89734E-04 | -3.88424E-06 | -8.9663E-07 | 3.55035E-08 | -3.56438E-10 |
| 9 | 0 | -1.12725E-03 | -6.89841E-05 | -4.63941E-07 | -1.62051E-07 | 0 |
| 10 | 0 | -5.87874E-04 | -8.31786E-05 | 2.77664E-06 | -1.93492E-07 | 0 |
| 15 | 0 | -1.17541E-02 | 3.57416E-04 | -5.86048E-05 | 5.75674E-06 | -2.09336E-07 |
| 16 | 0 | -1.07772E-02 | 6.05058E-04 | -3.89222E-05 | 2.04301E-06 | -4.97521E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 9.79 | mm | 0.0392 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 16.53 | mm | 0.0661 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
