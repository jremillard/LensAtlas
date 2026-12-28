# Miniature camera lens, 6 elements, 6.776 mm, f/2.45

- lens: US9804364B2/example-4
- source: US9804364B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.776
- f_number: 2.45
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.776 mm at f/2.45, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -280.675 | 1.373 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -11.717 | 0.231 | air | asphere |
| 3 | infinity | 0.113 | air | stop |
| 4 | 11.876 | 1.086 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -4.375 | 0.04 | air | asphere |
| 6 | 7.551 | 0.6 | 1.6142 / 25.58 | element 3, asphere |
| 7 | 3.349 | 1.164 | air | asphere |
| 8 | -5.264 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 25.631 | 0.118 | air | asphere |
| 10 | 27.285 | 1.88 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.915 | 0.705 | air | asphere |
| 12 | 20.516 | 0.95 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.097 | 1.3 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.83E-03 | 2.318E-04 | -5.473E-06 | 0 | 0 | 0 | 0 |
| 2 | 0 | 2.692E-03 | -8.471E-05 | 9.967E-05 | 0 | 0 | 0 | 0 |
| 4 | 0.69 | 6.666E-03 | -1.511E-03 | 3.054E-04 | -1.955E-04 | 0 | 0 | 0 |
| 5 | 3.341 | 1.598E-02 | -7.374E-03 | 1.836E-03 | -2.417E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.245E-02 | -3.02E-04 | -1.349E-03 | 4.384E-04 | -4.986E-05 | 0 | 0 |
| 7 | -4.982 | -1.017E-02 | 4.467E-03 | -2.378E-03 | 4.997E-04 | -5.187E-05 | 0 | 0 |
| 8 | 0 | -1.718E-02 | -8.549E-04 | 8.395E-04 | -1.324E-04 | 3.13E-06 | 0 | 0 |
| 9 | 0 | -1.944E-02 | 2.333E-04 | 5.726E-05 | -8.707E-06 | 3.186E-06 | 0 | 0 |
| 10 | 0 | -9.262E-03 | 2.314E-04 | -1.765E-04 | 5.809E-05 | -4.349E-06 | 0 | 0 |
| 11 | -2.999 | -1.446E-02 | 3.133E-03 | -5.899E-04 | 8.688E-05 | -4.779E-06 | -7.517E-08 | 9.253E-09 |
| 12 | 0 | -1.116E-02 | 8.14E-04 | -1.782E-05 | 3.679E-08 | -3.628E-08 | 2.337E-09 | -3.692E-11 |
| 13 | -4.621 | -9.26E-03 | 9.985E-04 | -7.686E-05 | 3.571E-06 | -8.915E-08 | 8.99E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.776 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
