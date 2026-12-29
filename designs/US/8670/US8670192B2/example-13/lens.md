# Camera lens, 5 elements, 5.39 mm

- lens: US8670192B2/example-13
- source: US8670192B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 1.6
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.39 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.0584 | 1.4375 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1188 | 2.4024 | air |  |
| 3 | 9.2203 | 4.1894 | 1.7725 / 49.6 | element 2 |
| 4 | -8.1764 | 1.6871 | air |  |
| 5 | infinity | 2.4039 | air | stop |
| 6 | -4.2965 | 0.8414 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 9.2384 | 0.1803 | air | asphere |
| 8 | 5.1396 | 2.2586 | 1.53389 / 56 | element 4, asphere |
| 9 | -6.8954 | 0.2404 | air | asphere |
| 10 | 7.5892 | 1.9232 | 1.53389 / 56 | element 5, asphere |
| 11 | -17.2385 | 3 | air | asphere |
| 12 | infinity | 0.601 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.5865 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.6941217E-03 | -1.1376016E-03 | -2.4962918E-04 | 3.8312353E-05 | 4.0542793E-05 | 1.1841171E-05 | -1.1532597E-05 |
| 7 | -1 | -1.9612267E-03 | -1.1052671E-03 | -2.1948131E-04 | 9.5591962E-06 | 3.5278132E-06 | -5.488769E-05 | 1.7736173E-05 |
| 8 | -4.1504 | -6.6185586E-04 | 1.8843873E-03 | -7.1673398E-06 | -2.8963858E-05 | -1.1381264E-05 | -2.5373697E-06 | -4.1482322E-06 |
| 9 | -6.247 | -2.8983549E-03 | -9.4299547E-05 | 3.5326308E-05 | 1.2336303E-04 | 1.800056E-05 | 4.3119181E-06 | 0 |
| 10 | -1 | -2.4626533E-03 | -3.1516622E-04 | -3.1025268E-05 | 2.1468379E-06 | 1.4923555E-05 | 1.5811113E-05 | 0 |
| 11 | -1 | 1.8662833E-03 | 2.440765E-04 | -2.5033399E-05 | -2.8849868E-05 | 1.3356898E-05 | 2.1833442E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -5.083079E-06 |
| 7 | -2.7498392E-06 |
| 8 | 1.3098283E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
