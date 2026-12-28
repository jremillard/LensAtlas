# Camera lens, 8 elements, 48.84 mm, f/3.6

- lens: US11442245B2/example-5
- source: US11442245B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.84
- f_number: 3.6
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 48.84 mm at f/3.6, with a half field of 29.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.38 | 1.41 | 1.6398 / 34.47 | element 1 |
| 2 | 22.209 | 2.7 | 1.883 / 39.22 | element 2 |
| 3 | 50 | 2.88 | air |  |
| 4 | infinity | 6.5 | air | stop |
| 5 | 36.947 | 3 | 1.6935 / 53.18 | element 3, asphere |
| 6 | -129.708 | 2.26 | air | asphere |
| 7 | -16.214 | 1.01 | 1.6727 / 32.17 | element 4 |
| 8 | 23 | 5.29 | 1.8707 / 40.73 | element 5 |
| 9 | -21.05 | 4 | air |  |
| 10 | -10.401 | 2 | 1.6935 / 53.18 | element 6, asphere |
| 11 | -13.669 | 5.82 | air | asphere |
| 12 | -32.148 | 2 | 1.7552 / 27.53 | element 7 |
| 13 | 553.528 | 3 | air |  |
| 14 | 212.375 | 6 | 1.95375 / 32.32 | element 8 |
| 15 | -57.809 | 19.16 | air |  |
| 16 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.071287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -4.3707505E-05 | -4.3306735E-07 | -5.5804768E-07 | -8.0027824E-09 | 3.5902068E-09 | 4.4711695E-10 | -1.7573484E-10 |
| 6 | 0 | -9.6105123E-05 | 1.9212569E-06 | -8.5668678E-07 | -1.6013757E-08 | -8.3227814E-10 | 4.7908619E-10 | -3.4660063E-11 |
| 10 | 0 | 1.4797454E-04 | 8.8452449E-06 | 4.9701757E-09 | 9.1392512E-08 | 7.0553411E-09 | -1.1594046E-10 | -7.3299775E-11 |
| 11 | 0 | 1.6916886E-04 | -7.7675551E-06 | 2.3112837E-06 | -1.6391478E-08 | -8.2732702E-09 | -2.9022246E-10 | 2.5620674E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | -2.5563945E-11 | -3.6936627E-12 | -4.6614703E-14 | 9.017714E-14 | 1.6499968E-14 | 2.541929E-16 | 1.7267336E-16 |
| 6 | -5.9538971E-12 | -1.1696405E-12 | -1.0452064E-13 | -1.021185E-15 | 1.1638832E-15 | 1.5197303E-16 | -3.171237E-17 |
| 10 | -6.8559264E-12 | -2.1649008E-13 | 3.6418769E-14 | 7.6341071E-15 | 6.9040638E-16 | 2.6917744E-17 | -3.5561484E-18 |
| 11 | 3.539489E-12 | 1.640934E-13 | -1.4416768E-14 | -3.2603129E-15 | -2.9423023E-16 | -6.7143418E-18 | 2.1405181E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | 2.782504E-16 | -1.0653375E-16 | 8.2140895E-18 |
| 6 | -1.3611014E-19 | 6.4080645E-18 | -7.8166583E-19 |
| 10 | -8.5525038E-19 | -5.7118302E-20 | 1.1737306E-20 |
| 11 | 4.075147E-19 | 2.7056396E-20 | -4.3530299E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.84 | mm | 0.195 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.11 | mm | 0.0884 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
