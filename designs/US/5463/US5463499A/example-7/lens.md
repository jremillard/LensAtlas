# Zoom lens, 5 elements, 39.13 to 87 mm, f/3.6 to 8

- lens: US5463499A/example-7
- source: US5463499A
- example: Example 7 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 87
- f_number: 3.6 to 8
- half_field_deg: 28.4 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 39.13 to 87 mm at f/3.6 to 8, with a half
field of 28.4 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.13 | 3.6 | 28.4 | 8.72 | 14.13 |
| 2 | 60 | 5.5 | 19.7 | 4.15 | 32.9 |
| 3 | 87 | 8 | 13.9 | 1.49 | 57.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.434 | 2 | 1.7495 / 35.3 | element 1, asphere |
| 2 | -34.072 | 4.88 | air | asphere |
| 3 | 44.439 | 3.5 | 1.51633 / 64.1 | element 2, asphere |
| 4 | -10.041 | 1.5 | 1.80518 / 25.4 | element 3 |
| 5 | -13.138 | d5 | air |  |
| 6 | 1280.856 | 3 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -44.442 | 4.74 | air |  |
| 8 | -10.845 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | -117.602 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.3992982E-04 | 1.1890545E-06 | 4.7529293E-08 | -2.5598455E-10 |
| 2 | 0 | -3.0307845E-04 | 2.9612906E-06 | 1.3834532E-08 | 0 |
| 3 | 0 | -9.6392728E-05 | 1.0985129E-06 | -6.0582298E-09 | 0 |
| 6 | 0 | 6.3255518E-05 | 1.1434083E-08 | 4.0663572E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | Example 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14.13 | mm | 0.23478 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.9 | mm | 0.36 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | Example 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.19 | mm | 0.522 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 6 is printed as -0.40663572 x 10^-8. Used here: +0.40663572 x 10^-8. With the
  printed sign the rays of the edge come 12 mm behind the paraxial focus at the long end, with plus
  they come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
