# Zoom lens, 7 elements, 6.46 to 18.4 mm, f/2.88 to 5.27

- lens: US7453651B2/embodiment-3
- source: US7453651B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.4
- f_number: 2.88 to 5.27
- half_field_deg: 36.56 to 13.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 4 aspheric surfaces. The focal length is 6.46 to 18.4 mm at f/2.88 to 5.27, with
a half field of 36.56 to 13.71 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 2.88 | 36.56 | 16.58 | 5.16 | 0.66 | 0.477124 |
| 2 | 10.9 | 3.77 | 22.62 | 7.5 | 4.45 | 4.57 | 0.482999 |
| 3 | 18.4 | 5.27 | 13.715 | 2.14 | 3.41 | 11.35 | 0.466398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.031 | 0.72 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 6.236 | 2.9 | air | asphere |
| 3 | 9.137 | 1.53 | 1.84666 / 23.78 | element 2 |
| 4 | 14.459 | d4 | air |  |
| 5 | 8.061 | 1.3 | 1.497 / 81.61 | element 3 |
| 6 | -37.43 | 0.35 | air |  |
| 7 | 4.219 | 1.64 | 1.497 / 81.61 | element 4, asphere |
| 8 | 8.45 | 0.3 | air | asphere |
| 9 | 5.955 | 0.4 | 2.1312 / 24.07 | element 5 |
| 10 | 3.709 | 2.73 | air |  |
| 11 | -1951.477 | 1.02 | 1.5927 / 35.45 | element 6 |
| 12 | -11.787 | d12 | air |  |
| 13 | -9.433 | 0.8 | 1.5247 / 56.24 | element 7 |
| 14 | -19.894 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.12764E-04 | -5.08827E-05 | 2.01876E-06 | -4.10348E-08 | 3.54643E-10 | 1.51903E-13 | -1.41468E-14 |
| 2 | 0 | 5.97221E-04 | -4.57095E-05 | 9.60821E-08 | 8.1612E-08 | -2.67099E-09 | 6.5935E-12 | 3.69631E-13 |
| 7 | 0 | -4.14341E-04 | 2.94773E-05 | -7.68014E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 5.59183E-04 | 5.54594E-05 | -1.17581E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
