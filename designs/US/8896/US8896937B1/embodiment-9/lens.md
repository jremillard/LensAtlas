# Wide-angle lens, 4 elements, 1.2 mm, f/2.25

- lens: US8896937B1/embodiment-9
- source: US8896937B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2.25
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly and
image capturing device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.2 mm at
f/2.25, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.004 | air | stop |
| 2 | 1.606 | 0.358 | 1.544 / 55.9 | element 1, asphere |
| 3 | -0.725 | 0.137 | air | asphere |
| 4 | -0.357 | 0.18 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.616 | -0.104 | air | asphere |
| 6 | infinity | 0.134 | air |  |
| 7 | -0.876 | 0.357 | 1.544 / 55.9 | element 3, asphere |
| 8 | -0.506 | 0.03 | air | asphere |
| 9 | 0.615 | 0.21 | 1.535 / 55.7 | element 4, asphere |
| 10 | 0.434 | 0.35 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 12.152 | -1.3867E+00 | -1.0073E+01 | 8.643E+02 | -4.1434E+04 | 8.5751E+05 | -8.4923E+06 | 3.1981E+07 |
| 3 | -0.88273 | -1.4258E+00 | -5.6713E+01 | 1.542E+03 | -2.4876E+04 | 2.2815E+05 | -1.1138E+06 | 2.2011E+06 |
| 4 | -7.5616 | -1.4148E+01 | 1.3497E+02 | -7.1227E+02 | 5.6313E+01 | 2.9845E+04 | -2.0899E+05 | 5.054E+05 |
| 5 | -22.1 | 2.7029E+00 | -6.6878E+01 | 7.0315E+02 | -4.1935E+03 | 1.4667E+04 | -2.918E+04 | 2.5851E+04 |
| 7 | 0.44911 | 1.2485E+01 | -1.5601E+02 | 1.2579E+03 | -6.4257E+03 | 2.0289E+04 | -3.6163E+04 | 2.7608E+04 |
| 8 | -5.3255 | -1.7883E+00 | 2.0734E+01 | -1.6453E+02 | 7.4046E+02 | -1.6917E+03 | 1.8274E+03 | -6.9867E+02 |
| 9 | -4.6601 | 1.4414E+00 | -1.0882E+01 | 2.857E+01 | -4.1616E+01 | 3.6687E+01 | -1.8787E+01 | 4.3316E+00 |
| 10 | -3.6412 | 9.5544E-01 | -7.2427E+00 | 1.9492E+01 | -2.994E+01 | 2.7095E+01 | -1.3388E+01 | 2.7663E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.83 | mm | 0.0146 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
