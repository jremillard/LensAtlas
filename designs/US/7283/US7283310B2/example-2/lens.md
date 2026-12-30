# Zoom lens, 10 elements, 7.843 to 39.635 mm, f/2.8 to 4.5

- lens: US7283310B2/example-2
- source: US7283310B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.843 to 39.635
- f_number: 2.8 to 4.5
- half_field_deg: 30.67 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.843 to 39.635 mm at f/2.8 to 4.5.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.843 | 2.8 | 30.67 | 0.8 | 20.01 | 8.69 | 1.98 |
| 2 | 15.841 | 3.13 | 15.37 | 9.57 | 8.14 | 8.91 | 5.16 |
| 3 | 39.635 | 4.5 | 6.17 | 18.65 | 1.5 | 20.02 | 2.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.488 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 19.156 | 3.6 | 1.6779 / 50.72 | element 2 |
| 3 | -390894.267 | d3 | air |  |
| 4 | 177.797 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.237 | 2 | air |  |
| 6 | 2214.408 | 0.8 | 1.72916 / 54.68 | element 4 |
| 7 | 14.895 | 1.2 | air |  |
| 8 | 13.788 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 60.326 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 10.975 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -33.341 | 0.1 | air | asphere |
| 13 | 5.712 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 10.692 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 10.692 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.3 | d16 | air |  |
| 17 | 11.921 | 2.2 | 1.48749 / 70.23 | element 10 |
| 18 | -10407.303 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.149 | -1.22308E-08 | 8.10316E-09 | -5.55681E-09 |
| 12 | -10.109 | 3.71688E-11 | 2.51887E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.843 | mm | 0.0314 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.841 | mm | 0.0634 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 39.635 | mm | 0.159 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
