# Camera lens, 9 elements, 16.431 mm, f/1.85

- lens: US9791665B2/example-5
- source: US9791665B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.431
- f_number: 1.85
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 16.431 mm at f/1.85, with a half field of 41.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.81991 | 1.3 | 1.59282 / 68.62 | element 1 |
| 2 | 14.56143 | 6.071 | air |  |
| 3 | 32.33422 | 1.3 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 11.63763 | 19.486 | air | asphere |
| 5 | 30.53515 | 2.775 | 1.84666 / 23.78 | element 3 |
| 6 | 95.09411 | 1.557 | air |  |
| 7 | 65.0405 | 3.845 | 1.437 / 95.1 | element 4 |
| 8 | -32.9371 | 2 | air |  |
| 9 | infinity | 5.127 | air | stop |
| 10 | -20.19167 | 1.3 | 1.71736 / 29.5 | element 5 |
| 11 | 24.36111 | 5.03 | 1.437 / 95.1 | element 6 |
| 12 | -27.7601 | 0.15 | air |  |
| 13 | 26.85919 | 4.562 | 1.59282 / 68.62 | element 7 |
| 14 | -49.34513 | 0.15 | air |  |
| 15 | 234.61037 | 2.949 | 1.6935 / 53.18 | element 8, asphere |
| 16 | -34.32621 | 1 | air | asphere |
| 17 | 30.6243 | 1.3 | 1.58913 / 61.25 | element 9 |
| 18 | 16.15025 | 22.098 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 2.988 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.8389812E-05 | -4.2128009E-07 | 2.6630661E-09 | 1.967935E-12 | -7.6121466E-14 | -2.2786345E-16 | 1.8895889E-18 |
| 4 | 0 | -1.3466132E-05 | -4.1060531E-07 | 9.9723366E-11 | -3.021311E-10 | 8.8140831E-12 | -1.0302804E-13 | 3.674094E-16 |
| 15 | 0 | -2.9436571E-05 | -5.0529376E-08 | 1.4723991E-08 | -6.4624959E-10 | 1.9315506E-11 | -3.5516639E-13 | 3.8618706E-15 |
| 16 | 0 | 9.773581E-06 | -1.4023466E-07 | 1.0397086E-08 | -1.6212833E-10 | 1.1995798E-12 | 3.815974E-16 | -2.7646707E-17 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 1.6589676E-20 | -8.2512638E-23 |
| 4 | 1.5494449E-18 | -1.0799365E-20 |
| 15 | -2.2599932E-17 | 5.4775753E-20 |
| 16 | -1.5337859E-19 | 1.5205826E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.431 | mm | 0.0657 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.734 | mm | 0.107 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
