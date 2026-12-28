# Wide-angle lens, 6 elements, 2.68 mm, f/2.3

- lens: US9933598B2/example-4
- source: US9933598B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.3
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 6 aspheric surfaces. The focal length is 2.68 mm at f/2.3, with a half field of
57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.559 | 1 | 1.804 / 46.58 | element 1 |
| 2 | 4.0574 | 1.465 | air |  |
| 3 | 40.5416 | 0.9482 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.7753 | 1.8645 | air | asphere |
| 5 | -125000 | 2.1 | 1.804 / 46.58 | element 3 |
| 6 | -7.0588 | 1.7783 | air |  |
| 7 | infinity | 0.8094 | air | stop |
| 8 | -43.0589 | 1.2665 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -7.5443 | 0.9121 | air | asphere |
| 10 | 5.0213 | 2.7091 | 1.61881 / 63.85 | element 5, asphere |
| 11 | -3.2613 | 0.135 | air | asphere |
| 12 | -4.168 | 1 | 1.92286 / 18.9 | element 6 |
| 13 | -37.7672 | 3.8616 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.9067861E-17 | 2.7642166E-02 | -1.1923954E-02 | 2.8712835E-03 | -2.491053E-04 | -1.982728E-04 | 6.7905072E-05 |
| 4 | 0 | -1.1472075E-17 | 2.9813577E-02 | -9.0433379E-03 | 2.6158786E-03 | -3.3854418E-04 | -3.9954139E-04 | 5.0193958E-05 |
| 8 | 0 | 2.5339524E-17 | -3.0406206E-03 | -1.2830141E-02 | 1.675388E-02 | -1.053446E-02 | 1.5151759E-03 | 1.0489993E-03 |
| 9 | 0 | 0 | -1.2103032E-02 | -4.389095E-03 | 7.1229371E-03 | -4.0458756E-03 | 6.5683833E-04 | 2.1287808E-04 |
| 10 | 0 | -5.2738271E-19 | -5.6325722E-03 | -6.889445E-04 | 1.5745687E-03 | -3.3373649E-04 | -1.0274161E-04 | 6.3400512E-05 |
| 11 | 0 | 0 | 7.9163705E-03 | 1.6559227E-03 | -2.0202857E-03 | 9.4485462E-04 | -4.751307E-05 | -9.1323672E-05 |

| surface | A10 |
|---|---|
| 3 | -6.4696913E-06 |
| 4 | 1.0576577E-05 |
| 8 | -3.7710768E-04 |
| 9 | -8.0300094E-05 |
| 10 | -6.3728663E-06 |
| 11 | 2.5896587E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
