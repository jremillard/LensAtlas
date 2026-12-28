# Zoom lens, 5 elements, 5 to 14.81 mm, f/3.31 to 5.54

- lens: US10551617B2/example-5
- source: US10551617B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 14.81
- f_number: 3.31 to 5.54
- half_field_deg: 41.42 to 14.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus which corrects chromatic
aberration in a wide wavelength range, and capsule endoscope". It has 5 elements and 5 aspheric
surfaces. The focal length is 5 to 14.81 mm at f/3.31 to 5.54, with a half field of 41.42 to 14.43
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -65.361, not a plane.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5 | 3.31 | 41.42 | 13.24 | 5.11 |
| 2 | 10.01 | 4.45 | 21.325 | 4.39 | 8.95 |
| 3 | 14.81 | 5.54 | 14.43 | 1.51 | 12.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.642 | 1.1 | 1.80625 / 40.91 | element 1 |
| 2 | 4.524 | 1.42 | air | asphere |
| 3 | 7.69 | 3.73 | 2.00069 / 25.46 | element 2 |
| 4 | 15.841 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 3.744 | 4 | 1.497 / 81.54 | element 3, asphere |
| 7 | -10.813 | 0.5 | 1.63387 / 23.38 | element 4, asphere |
| 8 | -12.855 | 4 | 1.68948 / 31.02 | element 5, asphere |
| 9 | 400.588 | d9 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.054 | 6.55457E-04 | 6.58358E-06 | -2.46289E-07 | 2.78647E-09 |
| 6 | -0.046 | -8.80173E-05 | -5.5879E-05 | 1.71697E-05 | -1.02603E-07 |
| 7 | 25.043 | -1.65043E-02 | 5.74313E-03 | -1.335E-03 | 1.03147E-04 |
| 8 | -20 | 2.70164E-04 | -1.54152E-02 | 2.73175E-03 | -1.67175E-04 |
| 9 | 0 | 4.26655E-04 | -1.52933E-04 | 3.30331E-05 | -1.04529E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.42 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.29 | mm | 0.0412 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.325 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.81 | mm | 0.0592 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.98 | mm | 0.0559 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.43 deg, position 3 | 3.8 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, curved
  image surface.
