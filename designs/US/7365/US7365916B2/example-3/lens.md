# Wide-angle lens, 17 elements, 9.6 mm, f/2.8

- lens: US7365916B2/example-3
- source: US7365916B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.6
- f_number: 2.8
- half_field_deg: 56.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Aspherical lens and optical instrument using
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 9.6 mm at f/2.8, with a
half field of 56.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.0209 | 3 | 1.83481 / 42.72 | element 1 |
| 2 | 29.8742 | 6.55 | air |  |
| 3 | 33.4995 | 2.47 | 1.74443 / 49.52 | element 2 |
| 4 | 13.7722 | 0.03 | 1.6935 / 53.22 | element 3, asphere |
| 5 | 13.7722 | 8.5 | air | asphere |
| 6 | 163.1457 | 2 | 1.603 / 65.47 | element 4 |
| 7 | 23.1139 | 4.87 | air |  |
| 8 | 37.1136 | 0.5 | 1.55389 / 38.09 | element 5, asphere |
| 9 | 181.7413 | 1.8 | 1.7725 / 49.61 | element 6 |
| 10 | 22.7507 | 6.91 | air |  |
| 11 | 25.4702 | 1.8 | 1.83481 / 42.72 | element 7 |
| 12 | 11.7615 | 9.47 | 1.6398 / 34.47 | element 8 |
| 13 | -33.1129 | 2.05 | air |  |
| 14 | -71.1891 | 1.31 | 1.83481 / 42.72 | element 9 |
| 15 | 10.6009 | 4.79 | 1.6398 / 34.47 | element 10 |
| 16 | -62.1288 | 2.5 | air |  |
| 17 | infinity | 2.5 | air | stop |
| 18 | 54.8944 | 4.07 | 1.57501 / 41.42 | element 11 |
| 19 | -13.6904 | 2 | 1.83481 / 42.72 | element 12 |
| 20 | 37.498 | 0.53 | air |  |
| 21 | 34.5873 | 4.28 | 1.5168 / 64.1 | element 13 |
| 22 | -14.2889 | 3.5 | air |  |
| 23 | -58.2123 | 0.8 | 1.83481 / 42.72 | element 14 |
| 24 | 29.3607 | 4.99 | 1.49782 / 82.52 | element 15 |
| 25 | -24.8031 | 0.1 | air |  |
| 26 | 52.2185 | 7 | 1.49782 / 82.52 | element 16 |
| 27 | -16.1773 | 1 | 1.834 / 37.16 | element 17 |
| 28 | -25.2494 | 39.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.5636 | 7.8427e-06 | -5.7179e-08 | -1.7445e-10 | 4.1395e-13 |
| 5 | -1.5636 | 7.8427e-06 | -5.7179e-08 | -1.7445e-10 | 4.1395e-13 |
| 8 | -3.4604 | -6.0804e-05 | -3.8043e-08 | -8.5317e-10 | 6.4739e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.6 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 4, the face between the glass and the thin aspheric layer, has the same asphere as surface
  5. The patent adds a cosine ripple (amplitude A = 0.010, period T = 17.99) to surface 4, to show
  the effect of a small error of shape. The ripple is left out here.
