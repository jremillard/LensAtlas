# Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.5

- lens: US8040615B2/example-7
- source: US8040615B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 60.1
- f_number: 3.5
- half_field_deg: 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.55 to 60.1 mm at
f/3.5, with a half field of 4.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.55 | 3.5 | 4.358 | 1.0202 | 15.43955 | 8.90776 | 3.92934 | 2.372215 |
| 2 | 30 | 3.8 | not given | 12.17258 | 4.28717 | 3.12446 | 9.71264 | 2.37254 |
| 3 | 60.1 | 3.5 | not given | 15.26467 | 1.19508 | 10.80427 | 2.03283 | 2.372829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8479 | 1.4 | 2.00069 / 25.46 | element 1 |
| 2 | 18.7624 | 5.9 | 1.433852 / 95.25 | element 2 |
| 3 | 167.907 | 0.1 | air |  |
| 4 | 16.8888 | 5.3 | 1.45457 / 90.91 | element 3, asphere |
| 5 | -5137.146 | d5 | air |  |
| 6 | -46.5253 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 4.2808 | 2.2 | air | asphere |
| 8 | 21.5453 | 1 | 1.804 / 46.58 | element 5 |
| 9 | 10.8456 | 0.6 | air |  |
| 10 | 9.0254 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 20.1834 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.4471 | 2.1 | 1.51428 / 63.97 | element 7, asphere |
| 14 | 20.0657 | 0.9 | air |  |
| 15 | 21.6048 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 6.2337 | 0.4 | air |  |
| 17 | 10.2439 | 1.8 | 1.456 / 91.2 | element 9 |
| 18 | -9.5325 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 9.4629 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.5553 | 2.6 | 1.433852 / 95.25 | element 11 |
| 22 | -46.2338 | d22 | air | asphere |
| 23 | infinity | 0.9 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5 | 3.3629E-06 | 0 |
| 7 | -1.4928 | 1.2905E-03 | -1.7632E-05 |
| 13 | -0.3632 | -2.9697E-04 | 0 |
| 22 | -100 | -3.0121E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.37189 | mm | 0.00949 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.37189 | mm | 0.015 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 60.1 | mm | 0.24 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.37189 | mm | 0.0301 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
