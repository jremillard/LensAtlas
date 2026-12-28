# Camera lens, 14 elements, 56.72 mm, f/1.75

- lens: US12613397B2/example-3
- source: US12613397B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.72
- f_number: 1.75
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.72 mm at f/1.75, with a half field of
26.2 degrees.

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
- Half field: 26.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10890.6716 | 1.7 | 1.5927 / 35.45 | element 1 |
| 2 | 55.4646 | 3.6204 | air |  |
| 3 | 59.8804 | 3.7388 | 1.95375 / 32.32 | element 2 |
| 4 | 105.0181 | 16.14 | air |  |
| 5 | 48.5178 | 4.0865 | 2.0509 / 26.94 | element 3 |
| 6 | 269.5101 | 1.8839 | air |  |
| 7 | 59.9189 | 4.422 | 1.55032 / 75.5 | element 4 |
| 8 | -184.7148 | 1.3 | 1.7888 / 28.43 | element 5 |
| 9 | 50.416 | 4.3915 | air |  |
| 10 | infinity | 7.7511 | air | stop |
| 11 | -63.8786 | 3.4429 | 1.76709 / 49.2 | element 6, asphere |
| 12 | -31.8061 | 0.5532 | air | asphere |
| 13 | -32.2619 | 1.3 | 1.5927 / 35.45 | element 7 |
| 14 | 20.97 | 12.6784 | 1.55032 / 75.5 | element 8 |
| 15 | -24.3899 | 0.7002 | air |  |
| 16 | -23.6114 | 1.22 | 1.7888 / 28.43 | element 9 |
| 17 | 52.4159 | 7.5722 | 1.92119 / 23.96 | element 10 |
| 18 | -37.3236 | 2.1 | air |  |
| 19 | 65.8872 | 8.7921 | 1.8707 / 40.73 | element 11 |
| 20 | -49.9272 | 1.42 | 1.5927 / 35.45 | element 12 |
| 21 | 41.4305 | 5.3311 | air |  |
| 22 | -112.0373 | 1.3 | 1.51742 / 52.15 | element 13 |
| 23 | -521.7952 | 3.1942 | air |  |
| 24 | -184.9883 | 2.6988 | 1.68948 / 31.02 | element 14, asphere |
| 25 | infinity | 17.6756 | air | asphere |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.1069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.0268276E-05 | 1.0054937E-08 | -9.7163327E-10 | 1.9966588E-11 | -2.4884664E-13 | 1.9156575E-15 | -9.1024204E-18 |
| 12 | 0 | -3.276403E-06 | -1.7260697E-09 | -3.4346518E-10 | 6.1383813E-12 | -6.7212144E-14 | 4.6024758E-16 | -2.0694433E-18 |
| 24 | 0 | -3.2738226E-05 | 3.7940694E-08 | -2.8463712E-10 | 2.8366374E-12 | -1.8493913E-14 | 7.6676513E-17 | -1.8910539E-19 |
| 25 | 0 | -2.7711425E-05 | 5.1580374E-09 | 3.2239054E-10 | -3.0752597E-12 | 1.8154324E-14 | -6.7224207E-17 | 1.5285685E-19 |

| surface | A18 | A20 |
|---|---|---|
| 11 | 2.4286346E-20 | -2.8150671E-23 |
| 12 | 5.4484028E-21 | -6.4892015E-24 |
| 24 | 2.5275398E-22 | -1.4103085E-25 |
| 25 | -1.9429292E-22 | 1.0530608E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.72 | mm | 0.227 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from surface 25, plane plates counted as thickness / index |  | 20.89 | mm | 0.0836 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, surface of
  the back focus.
