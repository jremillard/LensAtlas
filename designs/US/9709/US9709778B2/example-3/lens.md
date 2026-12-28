# Wide-angle lens, 9 elements, 5.62 mm, f/2.2

- lens: US9709778B2/example-3
- source: US9709778B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.62
- f_number: 2.2
- half_field_deg: 46.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 9 elements and 2 aspheric surfaces. The focal length is 5.62
mm at f/2.2, with a half field of 46.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1738 | 2.1 | 1.78472 / 25.68 | element 1 |
| 2 | 3.283 | 1.6573 | air |  |
| 3 | 15.2874 | 1.6746 | 1.80518 / 25.42 | element 2 |
| 4 | 4.2077 | 1.2388 | air |  |
| 5 | 11.2187 | 1.6596 | 1.95906 / 17.47 | element 3 |
| 6 | -6.9782 | 1.1015 | 1.76182 / 26.52 | element 4 |
| 7 | 8.9877 | 0.2998 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 8.709 | 3.122 | 1.51633 / 64.06 | element 5, asphere |
| 10 | -4.3242 | 0.1 | air | asphere |
| 11 | -12.2355 | 3.511 | 1.603 / 65.44 | element 6 |
| 12 | -3.7874 | 0.8 | 1.72151 / 29.23 | element 7 |
| 13 | -13.8172 | 0.1 | air |  |
| 14 | 23.5901 | 3.0797 | 1.603 / 65.44 | element 8 |
| 15 | -4.9787 | 1.5047 | 1.83481 / 42.73 | element 9 |
| 16 | -9.4006 | 0.6025 | air |  |
| 17 | infinity | 0.964 | 1.51633 / 64.14 |  |
| 18 | infinity | 8.2489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.0104251 | 4.9138462E-04 | -1.3504726E-05 | -4.4627627E-07 | 1.5023368E-07 |
| 10 | -0.40047569 | 3.8819966E-04 | 2.6700965E-05 | -3.9057996E-06 | 4.0630642E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.62 | mm | 0.0225 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.49 | mm | 0.038 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
