# Zoom lens, 14 elements, 9.17 to 86.94 mm, f/2.9 to 5.6

- lens: US7199940B2/example-3
- source: US7199940B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 9.17 to 86.94
- f_number: 2.9 to 5.6
- half_field_deg: 32.45 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 2
aspheric surfaces. The focal length is 9.17 to 86.94 mm at f/2.9 to 5.6, with a half field of 32.45
to 3.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d23 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.17 | 2.9 | 32.45 | 1.8 | 30.2796 | 6.075 | 4.5813 | 3.9359 | 0.999961 |
| 2 | 14 | 3.3 | 21.75 | 8.5666 | 24.8673 | 4.376 | 10.6699 | 2 | 1.000012 |
| 3 | 40 | 4.2 | 8.05 | 22.6824 | 10.3997 | 1.9073 | 15.937 | 6.5627 | 1.000095 |
| 4 | 86.94 | 5.6 | 3.7 | 28.3033 | 3.2 | 1.89 | 30.8487 | 4.3992 | 0.999836 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.2698 | 1.2 | 1.85026 / 32.35 | element 1 |
| 2 | 35.1339 | 6.9 | 1.49782 / 82.52 | element 2 |
| 3 | -1401.48 | 0.1 | air |  |
| 4 | 32.8607 | 5.2 | 1.62041 / 60.29 | element 3 |
| 5 | 161.2228 | d5 | air |  |
| 6 | 93.925 | 1.95 | 1.7433 / 49.23 | element 4 |
| 7 | 8.994 | 6.2 | air | asphere |
| 8 | -18.1325 | 0.9 | 1.58913 / 61.18 | element 5 |
| 9 | 27.1703 | 0.7 | air |  |
| 10 | 23.7608 | 2.75 | 1.84666 / 23.78 | element 6 |
| 11 | -162.3377 | d11 | air |  |
| 12 | 31.1726 | 0.9 | 1.85026 / 32.35 | element 7 |
| 13 | 17.8107 | 2.75 | 1.49782 / 82.52 | element 8 |
| 14 | -32.0272 | 1.2 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | 12.5579 | 4.1 | 1.60562 / 43.73 | element 9 |
| 17 | -15.9905 | 2.2 | 1.762 / 40.11 | element 10 |
| 18 | 15.8803 | d18 | air |  |
| 19 | 23.6848 | 3 | 1.79668 / 45.37 | element 11, asphere |
| 20 | -21.5414 | 0.7 | air |  |
| 21 | 49.7067 | 3.1 | 1.49782 / 82.52 | element 12 |
| 22 | -11.1874 | 2.1 | 1.834 / 37.17 | element 13 |
| 23 | 17.7867 | d23 | air |  |
| 24 | 21.1435 | 3 | 1.48749 / 70.24 | element 14 |
| 25 | -288.8441 | d25 | air |  |
| 26 | infinity | 2.76 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.441 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1 | -1.7675E-05 | -1.3043E-07 | -2.0242E-09 | 1.0615E-11 |
| 19 | 0 | -3.1677E-05 | 5.2912E-08 | -4.5995E-10 | 6.0246E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 86.94 | mm | 0.348 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
