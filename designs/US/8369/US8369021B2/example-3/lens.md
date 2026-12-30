# Zoom lens, 8 elements, 5.1 to 15 mm, f/3.6 to 6.04

- lens: US8369021B2/example-3
- source: US8369021B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 15
- f_number: 3.6 to 6.04
- half_field_deg: 31.25 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and 3 aspheric surfaces. The
focal length is 5.1 to 15 mm at f/3.6 to 6.04, with a half field of 31.25 to 11.3 degrees. The table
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.6 | 31.25 | 11.07012 | 5.83567 | 2.899893 |
| 2 | 8.75 | 4.53 | 18.95 | 4.68429 | 9.6225 | 2.899948 |
| 3 | 15 | 6.04 | 11.3 | 0.96652 | 16.10679 | 2.900157 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0961 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.0283 | 3.2496 | air | asphere |
| 3 | -45.7285 | 0.8 | 1.618 / 63.4 | element 2 |
| 4 | 16.3306 | 0.78 | air |  |
| 5 | 9.9066 | 1.2 | 1.84666 / 23.8 | element 3 |
| 6 | 23.4229 | d6 | air |  |
| 7 | 6.3806 | 1.2 | 1.755 / 52.3 | element 4 |
| 8 | 28.6099 | 0.5 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 6.6664 | 1 | 1.603 / 65.5 | element 5 |
| 11 | -39.1993 | 0.8 | 2.0033 / 28.3 | element 6 |
| 12 | 11.0815 | 0.7078 | air |  |
| 13 | 18.6839 | 1.5 | 1.49782 / 82.6 | element 7 |
| 14 | -10.6077 | 0.8 | 1.8061 / 40.4 | element 8 |
| 15 | -47.7071 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7882 | -1.0345E-04 | 2.5585E-06 | -8.0305E-09 | -3.3281E-10 |
| 2 | -0.6873 | 3.7938E-04 | 3.0503E-05 | -7.0795E-07 | 5.0351E-08 |
| 15 | -307.8406 | 1.5876E-03 | 4.2207E-05 | 1.7732E-05 | -1.7812E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
