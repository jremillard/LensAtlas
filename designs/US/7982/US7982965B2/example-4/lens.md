# Zoom lens, 9 elements, 9.44 to 18.13 mm, f/3.99 to 5.59

- lens: US7982965B2/example-4
- source: US7982965B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.44 to 18.13
- f_number: 3.99 to 5.59
- half_field_deg: 38.55 to 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 9 elements and 2 aspheric surfaces. The focal
length is 9.44 to 18.13 mm at f/3.99 to 5.59, with a half field of 38.55 to 21.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 9.44 | 3.99 | 38.55 | 8.661 | 3.7139 | 10.589261 |
| 2 | 12.96 | 4.72 | 29.25 | 4.5056 | 0.6895 | 17.768815 |
| 3 | 18.13 | 5.59 | 21.4 | 0.5063 | 4.9025 | 17.554664 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.1787 | 1 | 1.85049 / 40.19 | element 1, asphere |
| 2 | 5.3165 | 2.5731 | air | asphere |
| 3 | 11.0612 | 2 | 1.84666 / 23.78 | element 2 |
| 4 | 36.5497 | d4 | air |  |
| 5 | 17.0544 | 1 | 1.5927 / 35.31 | element 3 |
| 6 | 13.9075 | 1.7 | 1.755 / 52.32 | element 4 |
| 7 | 273.4983 | 0.6787 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 7.6462 | 2.9795 | 1.54814 / 45.87 | element 5 |
| 10 | -7.9955 | 1.9 | 1.75692 / 31.62 | element 6 |
| 11 | 7.9335 | 0.65 | air |  |
| 12 | 87.1421 | 1.0049 | 1.59319 / 67.87 | element 7 |
| 13 | -9.8241 | 0.259 | air |  |
| 14 | 69.228 | 1.2 | 1.59319 / 67.87 | element 8 |
| 15 | -30.0898 | d15 | air |  |
| 16 | -12.2369 | 1 | 1.64 / 60.03 | element 9 |
| 17 | -15.2548 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.0452E-05 | -1.5031E-08 | -1.1694E-08 | 2.125E-10 |
| 2 | -0.5079 | -9.8591E-05 | -1.9435E-06 | -2.426E-07 | 4.7837E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.44 | mm | 0.0378 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.59 | mm | 0.0424 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.96 | mm | 0.0518 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.77 | mm | 0.0711 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 18.13 | mm | 0.0725 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.56 | mm | 0.0702 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
