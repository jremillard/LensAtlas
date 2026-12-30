# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.47 to 5.73

- lens: US8238039B2/example-2
- source: US8238039B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.47 to 5.73
- half_field_deg: 38.34 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.47 to
5.73, with a half field of 38.34 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.47 | 38.335 | 2.07 | 27.416 | 6.418 | 37.991633 |
| 2 | 70 | 5.11 | 11.19 | 33.852 | 7.23 | 2.049 | 69.909782 |
| 3 | 131 | 5.73 | 6.07 | 48.965 | 1.8 | 1.45 | 81.333343 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.1007 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 68.0866 | 7.4621 | 1.48749 / 70.23 | element 2 |
| 3 | -789.7221 | 0.1 | air |  |
| 4 | 58.51 | 5.7779 | 1.658441 / 50.88 | element 3 |
| 5 | 205.2524 | d5 | air |  |
| 6 | 155.8421 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 91.9644 | 1.2 | 1.834807 / 42.72 | element 5 |
| 8 | 14.4078 | 6.8486 | air |  |
| 9 | -33.7631 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 52.331 | 0.1 | air |  |
| 11 | 35 | 4.0788 | 1.84666 / 23.78 | element 7 |
| 12 | -35.3134 | 1.1463 | air |  |
| 13 | -20.8608 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -46.1994 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 33.3603 | 2.9346 | 1.516798 / 64.19 | element 9 |
| 17 | -42.6922 | 0.1 | air |  |
| 18 | 24.9127 | 3.376 | 1.497 / 81.61 | element 10 |
| 19 | -38.2884 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | 573.084 | 3 | air |  |
| 21 | -37.4522 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -37.6846 | 1 | 1.5168 / 64.1 | element 13 |
| 23 | 31.212 | 1.6802 | 1.755199 / 27.51 | element 14 |
| 24 | 50.0206 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 64.5178 | 3.2899 | 1.51612 / 64.03 | element 15, asphere |
| 27 | -35.6588 | 0.5 | air |  |
| 28 | 500 | 2.0396 | 1.48749 / 70.41 | element 16 |
| 29 | -78.8097 | 1.3 | 1.85026 / 32.35 | element 17 |
| 30 | 50.861 | 0.8683 | air |  |
| 31 | 140.0573 | 3.6434 | 1.48749 / 70.41 | element 18 |
| 32 | -29.2586 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.8002E-05 | -3.7559E-08 | 6.8267E-11 | 8.7996E-14 |
| 21 | 8.7304 | 3.1486E-05 | 5.1049E-08 | 8.6475E-10 | 0 |
| 26 | -1.2727 | -3.4833E-05 | 2.5329E-08 | -1.861E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.991 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.912 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.333 | mm | 0.325 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
