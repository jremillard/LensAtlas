# Zoom lens, 7 elements, 6.42 to 18.29 mm, f/2.88 to 5.2

- lens: US7453651B2/embodiment-6
- source: US7453651B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.29
- f_number: 2.88 to 5.2
- half_field_deg: 36.74 to 13.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 5 aspheric surfaces. The focal length is 6.42 to 18.29 mm at f/2.88 to 5.2, with
a half field of 36.74 to 13.84 degrees. The table gives 3 positions.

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
| 1 | 6.42 | 2.88 | 36.74 | 18.63 | 4.66 | 0.3 | 0.491509 |
| 2 | 10.83 | 3.75 | 22.935 | 8.44 | 3.26 | 5.14 | 0.515805 |
| 3 | 18.29 | 5.2 | 13.835 | 2.37 | 1.49 | 13.12 | 0.515141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.417 | 0.92 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 6.303 | 2.88 | air | asphere |
| 3 | 9.455 | 1.59 | 1.84666 / 23.78 | element 2 |
| 4 | 14.273 | d4 | air |  |
| 5 | 11.44 | 1.33 | 1.497 / 81.61 | element 3 |
| 6 | -25.502 | 0.19 | air |  |
| 7 | 4.718 | 1.48 | 1.497 / 81.61 | element 4, asphere |
| 8 | 13.738 | 1.66 | air | asphere |
| 9 | 6.285 | 0.4 | 2.1312 / 24.07 | element 5 |
| 10 | 3.644 | 3.04 | air |  |
| 11 | 346.065 | 1.29 | 1.5927 / 35.45 | element 6 |
| 12 | -9.809 | d12 | air |  |
| 13 | -9.661 | 0.8 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -14.804 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.82119E-04 | -4.797E-05 | 1.76152E-06 | -3.43656E-08 | 3.81919E-10 | -2.52692E-12 | 9.15451E-15 |
| 2 | 0 | 4.45965E-04 | -5.38928E-05 | 7.06407E-07 | 1.97176E-08 | -2.80994E-10 | -1.52095E-11 | 1.51461E-13 |
| 7 | 0 | -3.04607E-04 | 9.29009E-06 | -5.01764E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.65149E-04 | 1.45214E-06 | -4.72614E-06 | 0 | 0 | 0 | 0 |
| 13 | 0 | 4.09114E-04 | 1.48145E-05 | 5.58023E-07 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 10.83 | mm | 0.0433 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 18.29 | mm | 0.0732 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
