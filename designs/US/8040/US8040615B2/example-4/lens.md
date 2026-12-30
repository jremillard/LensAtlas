# Zoom lens, 11 elements, 6.55 to 61 mm, f/3.5 to 3.7

- lens: US8040615B2/example-4
- source: US8040615B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 61
- f_number: 3.5 to 3.7
- half_field_deg: 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.55 to 61 mm at f/3.5
to 3.7, with a half field of 4.36 degrees. The table gives 3 positions.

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
| 1 | 6.55 | 3.5 | 4.358 | 1.0202 | 15.63505 | 10.13097 | 3.47935 | 0.153395 |
| 2 | 30 | 3.5 | not given | 12.36308 | 4.29217 | 3.05373 | 10.55659 | 0.153479 |
| 3 | 61 | 3.7 | not given | 15.22189 | 1.43336 | 12.83541 | 0.77491 | 0.153784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.5909 | 1.4 | 1.92286 / 20.88 | element 1 |
| 2 | 19.4777 | 5.2 | 1.49782 / 82.56 | element 2 |
| 3 | 115.1591 | 0.1 | air |  |
| 4 | 18.4332 | 5 | 1.49782 / 82.56 | element 3, asphere |
| 5 | 195.1358 | d5 | air |  |
| 6 | -80.2684 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 4.3262 | 2.2 | air | asphere |
| 8 | 89.295 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 15.1775 | 0.6 | air |  |
| 10 | 10.0334 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 28.1713 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.6537 | 2.1 | 1.51428 / 63.97 | element 7, asphere |
| 14 | -23.6916 | 0.9 | air |  |
| 15 | -327.0168 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 6.293 | 0.4 | air |  |
| 17 | 10.6945 | 1.8 | 1.456 / 91.2 | element 9 |
| 18 | -8.9087 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 13.0182 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 8.7558 | 2.6 | 1.45559 / 91.3 | element 11 |
| 22 | -37.1642 | d22 | air | asphere |
| 23 | infinity | 0.9 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5 | 2.4311E-06 | 0 |
| 7 | -1.8038 | 1.8793E-03 | -1.3317E-05 |
| 13 | -0.4293 | -4.0758E-04 | 0 |
| 22 | -100 | -3.3286E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.1532 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.1532 | mm | 0.015 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 61 | mm | 0.244 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.1532 | mm | 0.0305 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
