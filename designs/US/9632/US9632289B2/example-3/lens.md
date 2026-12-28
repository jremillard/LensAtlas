# Camera lens, 14 elements, 51.5 mm, f/2.87

- lens: US9632289B2/example-3
- source: US9632289B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.87
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 14 elements and 3 aspheric surfaces. The focal length is 51.5 mm at f/2.87, with a half field of
15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1518.1285 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 26.3136 | 6.5 | 1.59522 / 67.74 | element 2 |
| 3 | -53.5481 | 0.1 | air |  |
| 4 | 24.7803 | 3.94 | 1.7433 / 49.33 | element 3, asphere |
| 5 | -524.5779 | 1.6 | air |  |
| 6 | -84.4894 | 1.1 | 1.73077 / 40.5 | element 4, asphere |
| 7 | 19.9998 | 2.44 | air | asphere |
| 8 | -42.9989 | 0.94 | 1.5168 / 64.2 | element 5 |
| 9 | 26.1261 | 2.45 | 1.84666 / 23.78 | element 6 |
| 10 | 103.2064 | 9 | air |  |
| 11 | 76.4558 | 2.76 | 1.92286 / 20.88 | element 7 |
| 12 | -58.6881 | 2.87 | air |  |
| 13 | infinity | 11.65 | air | stop |
| 14 | -27.9922 | 0.96 | 1.74077 / 27.79 | element 8 |
| 15 | 29.1623 | 4.17 | 1.59522 / 67.74 | element 9 |
| 16 | -27.084 | 0.1 | air |  |
| 17 | 105.8903 | 2.45 | 1.618 / 63.33 | element 10 |
| 18 | -50.4769 | 1.71 | air |  |
| 19 | 38.6341 | 2.62 | 1.72916 / 54.68 | element 11 |
| 20 | -180.7987 | 1.85 | air |  |
| 21 | -113.0444 | 1 | 1.69895 / 30.13 | element 12 |
| 22 | 25.3257 | 2.4 | air |  |
| 23 | -38.0511 | 1.6 | 1.51742 / 52.43 | element 13 |
| 24 | -461.91 | 1.97 | air |  |
| 25 | -702.6803 | 2.65 | 1.66998 / 39.27 | element 14 |
| 26 | -52.4791 | 1 | air |  |
| 27 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 28 | infinity | 23.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.3491056E-05 | 4.793004E-06 | -8.2992155E-07 | -3.7963534E-08 | 1.1229057E-09 | 2.9961967E-10 | 2.4165618E-11 |
| 6 | 0 | 0 | 2.4332599E-05 | 0 | -2.8442128E-07 | 0 | 1.031013E-09 | 0 |
| 7 | 0 | -3.7312248E-05 | 3.1148247E-05 | -2.1847994E-06 | -1.6142985E-07 | -4.4062531E-09 | 1.2050734E-09 | 4.5607771E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 4 | 7.1585654E-13 | -1.0138865E-13 | -1.967497E-14 | -1.7542751E-15 | -3.348833E-17 | 1.9512417E-17 |
| 6 | 1.4221749E-12 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.0542759E-11 | -5.3430955E-13 | -2.3280524E-14 | 1.8968486E-14 | 1.7508796E-15 | -2.280439E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
