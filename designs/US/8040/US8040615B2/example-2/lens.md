# Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.6 to 3.7

- lens: US8040615B2/example-2
- source: US8040615B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 60.1
- f_number: 3.6 to 3.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.55 to 60.1 mm at f/3.6
to 3.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.55 | 3.6 | not given | 1.02022 | 15.97509 | 8.08567 | 3.99302 | 2.372382 |
| 2 | 30 | not given | not given | 12.1726 | 4.82271 | 2.30237 | 9.77632 | 2.372462 |
| 3 | 60.1 | 3.7 | not given | 15.26469 | 1.73062 | 9.98218 | 2.09651 | 2.372268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.7235 | 1.4 | 1.92286 / 20.88 | element 1 |
| 2 | 20.6571 | 5.9 | 1.4565 / 90.22 | element 2 |
| 3 | 212.5954 | 0.1 | air |  |
| 4 | 17.1979 | 5.3 | 1.45457 / 90.91 | element 3, asphere |
| 5 | 321.2332 | d5 | air |  |
| 6 | -50.6548 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 4.2633 | 2.2 | air | asphere |
| 8 | -92.431 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 23.5051 | 0.6 | air |  |
| 10 | 11.8678 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 55.8154 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.5193 | 2.1 | 1.51428 / 63.97 | element 7, asphere |
| 14 | -37.8518 | 0.9 | air |  |
| 15 | 49.7862 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 6.0285 | 0.5 | air |  |
| 17 | 12.6257 | 1.8 | 1.456 / 91.2 | element 9 |
| 18 | -11.7685 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 9.8698 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.7108 | 2.6 | 1.45559 / 91.3 | element 11 |
| 22 | -51.2524 | d22 | air | asphere |
| 23 | infinity | 0.9 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5 | 3.6484E-06 | 0 |
| 7 | -1.8591 | 1.935E-03 | -2.5804E-05 |
| 13 | -0.4481 | -3.0333E-04 | 0 |
| 22 | -100 | -2.5643E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 60.1 | mm | 0.24 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
