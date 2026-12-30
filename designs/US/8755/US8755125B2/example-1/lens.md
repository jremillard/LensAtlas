# Zoom lens, 12 elements, 4.55 to 104.57 mm, f/3.1 to 7.05

- lens: US8755125B2/example-1
- source: US8755125B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 104.57
- f_number: 3.1 to 7.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens unit and imaging apparatus
incorporating the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.55 to
104.57 mm at f/3.1 to 7.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.1 | not given | 0.32 | 16.82 | 3.54 | 2.37 | 5.25 |
| 2 | 21.1 | 5.15 | not given | 13.23 | 5.07 | 10.45 | 7.05 | 3.06 |
| 3 | 104.57 | 7.05 | not given | 26.71 | 0.54 | 9.65 | 15.19 | 1.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.63 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 25.376 | 0.1 | air |  |
| 3 | 26.504 | 3.35 | 1.497 / 81.54 | element 2 |
| 4 | -202.144 | 0.15 | air |  |
| 5 | 20.762 | 2.72 | 1.497 / 81.54 | element 3 |
| 6 | 103.805 | d6 | air |  |
| 7 | 67.214 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 5.625 | 3 | air |  |
| 9 | -9.891 | 0.45 | 1.74156 / 49.21 | element 5, asphere |
| 10 | 31.018 | 0.36 | air | asphere |
| 11 | 20.004 | 1.45 | 1.94595 / 17.98 | element 6 |
| 12 | -48.069 | d12 | air |  |
| 13 | infinity | 0.66 | air | stop |
| 14 | 7.119 | 2.7 | 1.58313 / 59.46 | element 7, asphere |
| 15 | -57.504 | 0.94 | air | asphere |
| 16 | 22.237 | 0.84 | 1.90366 / 31.32 | element 8 |
| 17 | 5.353 | 0.01 | 1.56384 / 60.67 | element 9 |
| 18 | 5.353 | 2.4 | 1.51633 / 64.14 | element 10 |
| 19 | -10.877 | d19 | air |  |
| 20 | -31.402 | 0.4 | 1.51633 / 64.14 | element 11 |
| 21 | 9.037 | d21 | air |  |
| 22 | 19.309 | 2.5 | 1.4971 / 81.56 | element 12, asphere |
| 23 | -12.531 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.2863E-05 | 1.4461E-05 | -2.6736E-06 | 7.3167E-08 |
| 10 | 0 | -7.6007E-05 | 1.2804E-05 | -2.052E-06 | 6.3399E-08 |
| 14 | 0 | -2.6473E-04 | 1.3257E-05 | -1.5481E-06 | 4.7987E-08 |
| 15 | 0 | 3.0059E-04 | 1.5872E-05 | -2.0781E-06 | 7.2991E-08 |
| 22 | 0 | 3.5939E-05 | -3.2962E-05 | 1.4721E-06 | -2.9151E-08 |
| 23 | 0 | 2.99E-04 | -4.04E-05 | 1.63E-06 | -2.87E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 21.1 | mm | 0.0844 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 104.57 | mm | 0.418 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
