# Zoom lens, 16 elements, 14.4 to 23.8 mm, f/2.88

- lens: US7359125B2/example-2
- source: US7359125B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 23.8
- f_number: 2.88
- half_field_deg: 57.35 to 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Two-lens-group zoom lens system". It has 16
elements and 3 aspheric surfaces. The focal length is 14.4 to 23.8 mm at f/2.88, with a half field
of 57.35 to 41.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 14.4 | 2.88 | 57.35 | 31.53 | 38.698053 |
| 2 | 18 | 2.88 | not given | 16.17 | 44.750356 |
| 3 | 23.8 | 2.88 | 41.9 | 1.2 | 54.500094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.9121 | 3.5 | 1.796681 / 45.37 | element 1 |
| 2 | 32.1468 | 10.798 | air |  |
| 3 | 40.3407 | 4 | 1.6779 / 55.34 | element 2 |
| 4 | 18.9364 | 11.0511 | air | asphere |
| 5 | 67.5881 | 2.5 | 1.740999 / 52.64 | element 3 |
| 6 | 24.5702 | 0.3 | 1.55389 / 38.09 | element 4 |
| 7 | 27.668 | 12.87 | air | asphere |
| 8 | -70.8839 | 1 | 1.49782 / 82.52 | element 5 |
| 9 | 52.2167 | 3.9475 | 1.625882 / 35.7 | element 6 |
| 10 | 87.3997 | 0.1632 | air |  |
| 11 | 53.5952 | 6.0276 | 1.834 / 37.16 | element 7 |
| 12 | -428.5366 | d12 | air |  |
| 13 | 36.1363 | 1 | 1.834 / 37.2 | element 8 |
| 14 | 20.5624 | 5.0757 | 1.60562 / 43.71 | element 9 |
| 15 | -797.7798 | 5.86 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 57.8205 | 3.8995 | 1.496999 / 81.54 | element 10 |
| 18 | -70.7712 | 9.074 | air |  |
| 19 | -33.341 | 1 | 1.803834 / 33.89 | element 11 |
| 20 | 40.3001 | 0.1 | air |  |
| 21 | 24.2732 | 4.6437 | 1.72825 / 28.46 | element 12 |
| 22 | 127.1802 | 0.3699 | air |  |
| 23 | 37.374 | 1.3816 | 1.834 / 37.16 | element 13 |
| 24 | 15.2851 | 7.2505 | 1.455999 / 90.28 | element 14 |
| 25 | -53.3415 | 0.1 | air |  |
| 26 | 183.4769 | 1 | 1.834807 / 42.71 | element 15 |
| 27 | 44.9959 | 6.3623 | 1.58913 / 61.13 | element 16 |
| 28 | -33.7951 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -1.0802 | -1.3215E-06 | 7.5854E-09 | -5.4625E-11 | 9.5721E-14 | -5.3878E-17 | 0 |
| 7 | -2.0473 | 2.6047E-05 | -1.8488E-08 | 2.0819E-10 | -5.927E-13 | 6.0018E-16 | -7.4037E-20 |
| 28 | 2.7752 | 1.6048E-05 | 4.9751E-09 | 1.0564E-10 | -4.4235E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.8 | mm | 0.0952 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
