# Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.5 to 3.6

- lens: US8040615B2/example-5
- source: US8040615B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 60.1
- f_number: 3.5 to 3.6
- half_field_deg: 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.55 to 60.1 mm at f/3.5
to 3.6, with a half field of 4.36 degrees. The table gives 3 positions.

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
| 1 | 6.55 | 3.5 | 4.358 | 1.0202 | 15.30818 | 8.76585 | 4.01583 | 2.371787 |
| 2 | 30 | 3.6 | not given | 12.17258 | 4.1558 | 2.98255 | 9.79913 | 2.371526 |
| 3 | 60.1 | 3.6 | not given | 15.26467 | 1.06371 | 10.66236 | 2.11932 | 2.371517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2824 | 1.4 | 1.92286 / 20.88 | element 1 |
| 2 | 21.0438 | 5.9 | 1.4565 / 90.22 | element 2 |
| 3 | 228.8413 | 0.1 | air |  |
| 4 | 17.1969 | 5.3 | 1.45457 / 90.91 | element 3, asphere |
| 5 | 384.2679 | d5 | air |  |
| 6 | -48.0949 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 4.3298 | 2.2 | air | asphere |
| 8 | 67.237 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 14.7215 | 0.6 | air |  |
| 10 | 10.4892 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 35.3651 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.3545 | 2.1 | 1.51428 / 63.97 | element 7, asphere |
| 14 | 20.6091 | 0.9 | air |  |
| 15 | 22.0033 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 6.1272 | 0.4 | air |  |
| 17 | 10.2439 | 1.8 | 1.456 / 91.2 | element 9 |
| 18 | -9.5325 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 9.9547 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.7749 | 2.6 | 1.45559 / 91.3 | element 11 |
| 22 | -50.2288 | d22 | air | asphere |
| 23 | infinity | 0.9 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5 | 3.7671E-06 | 0 |
| 7 | -1.7125 | 1.6207E-03 | -2.2989E-05 |
| 13 | -0.3382 | -3.3048E-04 | 0 |
| 22 | -100 | -2.7318E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.37189 | mm | 0.00949 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.37189 | mm | 0.015 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 60.1 | mm | 0.24 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.37189 | mm | 0.0301 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
