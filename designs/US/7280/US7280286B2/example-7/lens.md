# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9

- lens: US7280286B2/example-7
- source: US7280286B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.6 to 5.9
- half_field_deg: 40.35 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.6 to 5.9, with a half field of 40.35 to
6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d23 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 40.35 | 2.1 | 20.47 | 19.97 | 2.71 | 11.5 | 1.71 | 38.00472 |
| 2 | 50 | 4.9 | 16.15 | 24.69 | 8.74 | 8.24 | 10.05 | 4.16 | 2.22 | 54.099609 |
| 3 | 131 | 5.9 | 6.35 | 49.82 | 2.5 | 2 | 13.21 | 1 | 2.43 | 66.793636 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.6422 | 2 | 1.801 / 35 | element 1 |
| 2 | 51.5283 | 8.3 | 1.48749 / 70.5 | element 2 |
| 3 | -462.8887 | 0.1 | air |  |
| 4 | 55.255 | 5.5 | 1.6968 / 55.5 | element 3 |
| 5 | 587.3002 | d5 | air |  |
| 6 | 96.3839 | 0.15 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 73.9739 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 13.6155 | 6.5 | air |  |
| 9 | -36.2865 | 1 | 1.79952 / 42.2 | element 6 |
| 10 | 42.0067 | 0.1 | air |  |
| 11 | 28.5709 | 4.8 | 1.84666 / 23.8 | element 7 |
| 12 | -32.0747 | 0.8 | air |  |
| 13 | -21.8196 | 1 | 1.7859 / 44.2 | element 8 |
| 14 | -167.077 | d14 | air |  |
| 15 | 68.3479 | 2.7 | 1.62041 / 60.3 | element 9 |
| 16 | -31.0076 | 0.1 | air |  |
| 17 | 25.3437 | 3.6 | 1.48749 / 70.5 | element 10 |
| 18 | -29.8606 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -639.6293 | d19 | air |  |
| 20 | -32.1617 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | 25.2558 | 0.07 | air |  |
| 22 | 25.5354 | 2.3 | 1.80518 / 25.4 | element 13 |
| 23 | 149.6527 | d23 | air |  |
| 24 | 68.7863 | 5.1 | 1.49782 / 82.6 | element 14 |
| 25 | -22.7752 | 0.1 | air |  |
| 26 | 72.2479 | 4.6 | 1.49782 / 82.6 | element 15 |
| 27 | -27.9147 | 1 | 1.7725 / 49.6 | element 16 |
| 28 | -36.0459 | 0.05 | 1.55389 / 38.1 | element 17 |
| 29 | -34.3293 | d29 | air | asphere |
| 30 | -29.1501 | 1.2 | 1.801 / 35 | element 18 |
| 31 | -109.0652 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.1773E-05 | -9.7337E-09 | -7.9251E-11 | 3.8347E-13 |
| 29 | 0 | 1.2318E-05 | 3.1586E-08 | -1.5661E-10 | 6.4193E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
