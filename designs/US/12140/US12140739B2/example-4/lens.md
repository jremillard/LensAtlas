# Zoom lens, 18 elements, 24.8 to 67.9 mm, f/3.5

- lens: US12140739B2/example-4
- source: US12140739B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 3.5
- half_field_deg: 42.54 to 17.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/3.5, with a half field of 42.54 to 17.22 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d13 | d26 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 3.5 | 42.54 | 2 | 17.679 | 20.371 | 4.463 | 8.754 | 3.289 | 11.75513 |
| 2 | 50 | 3.5 | 22.92 | 19.897 | 14.397 | 5.813 | 2.867 | 8.749 | 13.586 | 20.531108 |
| 3 | 67.9 | 3.5 | 17.22 | 29.314 | 13.852 | 2 | 2 | 8.885 | 24.053 | 22.231576 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 161.6173 | 3 | 1.59319 / 67.9 | element 2 |
| 3 | 233.4567 | 0.2 | air |  |
| 4 | 88.3647 | 5.578 | 1.816 / 46.59 | element 3 |
| 5 | 1494.7667 | d5 | air |  |
| 6 | 500 | 2 | 1.67798 / 54.89 | element 4, asphere |
| 7 | 20.0442 | d7 | air |  |
| 8 | -23.6909 | 1.2 | 1.59319 / 67.9 | element 5 |
| 9 | -99.5585 | 0.2 | air |  |
| 10 | 130.0428 | 3.826 | 1.85 / 27.03 | element 6 |
| 11 | -52.3275 | 1.221 | air |  |
| 12 | -32.7025 | 1.2 | 1.603 / 65.44 | element 7 |
| 13 | -46.7034 | d13 | air |  |
| 14 | infinity | 1.658 | air | stop |
| 15 | 42.4477 | 4.725 | 1.7552 / 27.57 | element 8 |
| 16 | -240.9219 | 1.366 | air |  |
| 17 | 27.1858 | 6.996 | 1.49782 / 82.57 | element 9 |
| 18 | -51.9273 | 1.3 | 2.00069 / 25.46 | element 10 |
| 19 | 50.0514 | 2.382 | air |  |
| 20 | 108.1669 | 2.719 | 1.66755 / 41.87 | element 11, asphere |
| 21 | -76.2004 | 0.2 | air |  |
| 22 | -3410.9598 | 1.2 | 1.85478 / 24.8 | element 12 |
| 23 | 20.2029 | 7.635 | 1.49782 / 82.57 | element 13 |
| 24 | -49.1628 | 1.439 | air |  |
| 25 | 149.7679 | 6.074 | 1.72825 / 28.38 | element 14 |
| 26 | -30.1914 | d26 | air | asphere |
| 27 | -162.6654 | 2.46 | 1.94594 / 17.98 | element 15 |
| 28 | -61.8074 | 0.2 | air |  |
| 29 | 86.8437 | 2.035 | 1.804 / 46.6 | element 16 |
| 30 | 28.2564 | d30 | air |  |
| 31 | -20.2693 | 1.3 | 1.9515 / 29.83 | element 17, asphere |
| 32 | -44.8147 | d32 | air |  |
| 33 | 15425.48 | 2.506 | 1.84666 / 23.8 | element 18 |
| 34 | -190.6511 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.50942E-06 | -6.77248E-09 | 6.81523E-12 | -1.86349E-15 |
| 20 | 0 | -2.45608E-05 | -6.09341E-09 | 4.2389E-11 | -3.30984E-13 |
| 26 | 0 | -1.46127E-06 | -1.78339E-08 | 1.84178E-11 | -1.65357E-13 |
| 31 | 0 | -1.14793E-07 | -2.17369E-08 | 6.66752E-11 | -6.03155E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.54 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.53 | mm | 0.0821 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.23 | mm | 0.0889 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
