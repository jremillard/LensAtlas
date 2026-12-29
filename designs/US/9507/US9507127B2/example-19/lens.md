# Camera lens, 7 elements, 4.85 mm

- lens: US9507127B2/example-19
- source: US9507127B2
- example: Example 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 1.5
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.85 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0106 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.8293 | 2.8 | air |  |
| 3 | -31.0317 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -12.1936 | 0.3 | air |  |
| 5 | 14.4831 | 2.104 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -26.9416 | 0.2 | air | asphere |
| 7 | infinity | 0.7482 | air | stop |
| 8 | -7.9475 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | -220.9192 | 0.7558 | air | asphere |
| 10 | -83.0874 | 2.8242 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -7.8131 | 0.2 | air | asphere |
| 12 | 5.8685 | 4.2097 | 1.618 / 63.3 | element 6 |
| 13 | -9.0197 | 0.88 | air |  |
| 14 | -5.3751 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.97983 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.34193279 | -6.3771972E-04 | 1.6370081E-05 | -4.9800689E-06 | -8.9123527E-08 | 5.890088E-09 | 2.985906E-09 | 8.4762777E-10 |
| 6 | 11.006027 | -1.6809586E-03 | -1.2042583E-04 | 6.5197806E-07 | 5.0089674E-07 | 1.1268365E-07 | 1.1598765E-08 | -1.4973251E-09 |
| 8 | -0.903912227 | 3.1892472E-03 | -2.4001475E-04 | 1.1192829E-05 | 1.499604E-06 | 1.0928062E-07 | -2.0792985E-08 | -9.5516315E-10 |
| 9 | -1 | 5.991963E-03 | 2.2543612E-04 | 2.9253843E-06 | 3.0057103E-07 | -2.6859917E-08 | -8.535549E-09 | 3.7621402E-10 |
| 10 | 0 | 2.2021407E-03 | 2.642113E-04 | -1.4711465E-05 | -4.6989346E-07 | -2.5092125E-08 | 8.2799824E-10 | -7.1905854E-11 |
| 11 | -1.19765591 | -3.5815697E-04 | -2.8087034E-05 | -1.9644925E-06 | -3.3923381E-08 | -1.7701009E-09 | -9.2765556E-10 | -4.3637444E-11 |
| 14 | -3.8533121 | -5.180169E-03 | 2.4709447E-06 | 8.6041312E-07 | -5.052154E-07 | 6.2242325E-08 | 2.1116828E-08 | -3.0768516E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -8.0185639E-11 | 5.586926E-13 |
| 6 | -1.038491E-10 | 8.0636783E-12 |
| 8 | 3.9620399E-10 | -3.9449301E-11 |
| 9 | -6.6118151E-11 | -3.7319154E-12 |
| 10 | 6.8388529E-11 | -1.6432139E-12 |
| 11 | -2.073993E-12 | 1.1348684E-12 |
| 14 | 1.3664841E-10 | 5.0298887E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
