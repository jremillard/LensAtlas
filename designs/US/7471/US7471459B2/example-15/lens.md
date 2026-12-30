# Zoom lens, 6 elements, 6.61 to 19.108 mm, f/3.48 to 5.8

- lens: US7471459B2/example-15
- source: US7471459B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 19.108
- f_number: 3.48 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.61 to 19.108 mm at
f/3.48 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.48 | not given | 13.97 | 2.98 | 5.54 |
| 2 | 12.752 | 4.64 | not given | 4.45 | 3.71 | 9.39 |
| 3 | 19.108 | 5.8 | not given | 0.9 | 3.63 | 13.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.064 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 5.104 | 1.87 | air |  |
| 3 | 10.613 | 1.5 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 17.74 | d4 | air | asphere |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.218 | 1.25 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 16.475 | 0.5 | 1.72825 / 28.46 | element 4 |
| 8 | 3 | 1.98 | 1.58313 / 59.38 | element 5 |
| 9 | 6.705 | d9 | air | asphere |
| 10 | 15.406 | 1.2 | 1.52511 / 56.22 | element 6, asphere |
| 11 | 679.942 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -13.399 | 1.00692E-03 | -5.17345E-05 | 2.70682E-06 | -8.69858E-08 |
| 4 | 4.762 | -9.39622E-04 | 1.08563E-05 | -5.52833E-07 | -3.72262E-08 |
| 6 | -1.661 | 2.81854E-03 | 3.99977E-05 | 1.4303E-06 | 1.39779E-07 |
| 9 | -1.556 | 5.79158E-03 | 5.27276E-04 | 2.64149E-07 | 1.62265E-05 |
| 10 | -14.699 | 1.27364E-03 | 1.39733E-04 | 2.54309E-05 | -7.92228E-07 |
| 11 | 0 | 6.13478E-04 | 1.52095E-04 | 7.94767E-06 | 1.36613E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 12.752 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 19.108 | mm | 0.0764 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
