# Zoom lens, 7 elements, 4.33 to 17.36 mm, f/2.05 to 4.32

- lens: US9122041B2/embodiment-3
- source: US9122041B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 17.36
- f_number: 2.05 to 4.32
- half_field_deg: 47.31 to 15.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
including the same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.33 to 17.36 mm
at f/2.05 to 4.32, with a half field of 47.31 to 15.14 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.05 | 47.315 | 16.278 | 4.541 | 2.122 |
| 2 | 10.85 | 3.19 | 23.41 | 3.822 | 12.637 | 1.916 |
| 3 | 17.36 | 4.32 | 15.145 | 0.666 | 20.446 | 1.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.511 | 1.564 | 1.85 / 40.3 | element 1, asphere |
| 2 | 7.175 | 2.458 | air | asphere |
| 3 | 16.123 | 1.907 | 2.099 / 16.8 | element 2, asphere |
| 4 | 40.8 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.301 | 1.436 | 1.85 / 40.3 | element 3, asphere |
| 7 | 200 | 0.1 | air | asphere |
| 8 | 8.144 | 1.664 | 1.836 / 37.8 | element 4 |
| 9 | -109.835 | 0.411 | 1.846 / 20.5 | element 5 |
| 10 | 4.452 | 0.887 | air |  |
| 11 | -43.761 | 1.846 | 1.775 / 33.5 | element 6 |
| 12 | -14.64 | d12 | air |  |
| 13 | 14.23 | 2 | 1.619 / 63.9 | element 7, asphere |
| 14 | -58.568 | d14 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.1 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.1 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 6.342814 | 1.329494E-04 | -1.338794E-06 | 4.135658E-09 |
| 2 | -0.382267 | -4.932469E-05 | 3.352504E-06 | -1.314503E-07 |
| 3 | 0 | 3.3048E-05 | 3.411151E-07 | 0 |
| 6 | 0.305551 | -3.868266E-04 | 2.388153E-06 | -7.704624E-07 |
| 7 | -3620.7644 | 8.257634E-05 | 3.027387E-06 | -6.353223E-07 |
| 13 | -14.769404 | 3.627904E-04 | -4.113933E-06 | 1.422054E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.85 | mm | 0.0434 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 17.36 | mm | 0.0694 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
