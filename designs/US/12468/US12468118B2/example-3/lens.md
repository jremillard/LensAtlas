# Wide-angle lens, 13 elements, 9.315 mm, f/1.77

- lens: US12468118B2/example-3
- source: US12468118B2
- example: Example 3, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.315
- f_number: 1.77
- half_field_deg: 49.76
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 13 elements and 6 aspheric
surfaces. The focal length is 9.315 mm at f/1.77, with a half field of 49.76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7611 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.9059 | 1.2 | 1.95375 / 32.3 | element 1 |
| 2 | 10.541 | 2.9672 | air |  |
| 3 | 12.4907 | 2.5 | 1.51602 / 56.5 | element 2, asphere |
| 4 | 7.2859 | 11.9012 | air | asphere |
| 5 | -14.8729 | 0.8 | 1.497 / 81.6 | element 3 |
| 6 | 73.9155 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 73.9155 | 2.345 | 2.001 / 29.1 | element 5 |
| 8 | -18.5301 | 2.2766 | air |  |
| 9 | -12.0144 | 1 | 1.497 / 81.6 | element 6 |
| 10 | -17.341 | 1 | air |  |
| 11 | infinity | 4.3287 | air | stop |
| 12 | 15.2834 | 4.083 | 1.53775 / 74.7 | element 7 |
| 13 | -42.6242 | 0.5172 | air |  |
| 14 | infinity | 0.8 | 1.95375 / 32.3 | element 8 |
| 15 | 13.2362 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 13.2362 | 3.6765 | 1.497 / 81.6 | element 10 |
| 17 | -24.731 | 0.9349 | air |  |
| 18 | 106.1389 | 4.0438 | 1.51602 / 56.5 | element 11, asphere |
| 19 | -19.8065 | 1.2 | air | asphere |
| 20 | -11.1191 | 2.2681 | 1.6419 / 22.5 | element 12, asphere |
| 21 | -21.6942 | 3.4597 | air | asphere |
| 22 | 30.8359 | 3.6781 | 1.48749 / 70.4 | element 13 |
| 23 | -42.5934 | 10.8022 | air |  |
| 24 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.270512 | 8.23955E-05 | -1.41872E-06 | 1.25669E-08 | -6.48285E-11 |
| 4 | -0.998814 | 1.52609E-04 | -2.63666E-06 | 7.17647E-09 | -1.52969E-10 |
| 18 | 0 | -2.28763E-04 | -4.54975E-06 | 1.65888E-08 | -4.77889E-10 |
| 19 | 0 | -8.38116E-05 | -5.31109E-06 | 5.08478E-08 | -3.19373E-10 |
| 20 | 0 | 1.0264E-03 | -1.11239E-05 | 8.24437E-08 | -1.66997E-10 |
| 21 | 0 | 7.73439E-04 | -4.36622E-06 | -1.82425E-08 | 2.651E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.315 | mm | 0.0373 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.7611 deg | 10 | mm | 0.2 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
