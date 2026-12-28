# Zoom lens, 10 elements, 1.777 to 4.409 mm, f/3.5 to 5.21

- lens: US10967794B2/example-3
- source: US10967794B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.777 to 4.409
- f_number: 3.5 to 5.21
- half_field_deg: 101 to 36.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 10
elements and 5 aspheric surfaces. The focal length is 1.777 to 4.409 mm at f/3.5 to 5.21, with a
half field of 101 to 36.82 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 1.7766 | 3.50302 | 101 | 3.6539 | 1.8478 |
| 2 | 4.4094 | 5.21491 | 36.824 | 0.3 | 5.2017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.248 | 0.5 | 2.001 / 29.1 | element 1 |
| 2 | 3.7473 | 2.8071 | air |  |
| 3 | -33.536 | 0.5 | 1.80998 / 40.9 | element 2, asphere |
| 4 | 2.9079 | 0.2295 | air | asphere |
| 5 | 3.2508 | 0.5 | 2.1042 / 17 | element 3 |
| 6 | 5.3225 | d6 | air |  |
| 7 | 3.9016 | 0.5672 | 1.84666 / 23.9 | element 4 |
| 8 | 86.5163 | 0.2677 | air |  |
| 9 | infinity | 0.2677 | air | stop |
| 10 | 6.1772 | 0.8613 | 1.68893 / 31.1 | element 5, asphere |
| 11 | -3.0071 | 0.006 | 1.56732 / 42.8 | element 6 |
| 12 | -3.0071 | 0.3 | 2.00272 / 19.3 | element 7 |
| 13 | 5.6997 | 0.3 | air |  |
| 14 | 21.0968 | 0.8379 | 1.63854 / 55.4 | element 8 |
| 15 | -3.1892 | 0.3 | air |  |
| 16 | 4.8967 | 0.5333 | 1.883 / 40.8 | element 9 |
| 17 | 7.4222 | d17 | air |  |
| 18 | -5.7895 | 1 | 1.82115 / 24.1 | element 10, asphere |
| 19 | -10.2585 | 0.9206 | air | asphere |
| 20 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.46699E-03 | 3.04731E-04 | -1.43458E-05 | 1.21014E-07 |
| 4 | 0 | -2.87134E-03 | 3.1755E-04 | -3.77317E-07 | -1.99125E-06 |
| 10 | 0 | -8.28749E-03 | 1.02678E-02 | -1.66571E-02 | 8.9618E-03 |
| 18 | 0 | -1.27485E-02 | 1.01248E-04 | -9.31178E-07 | -1.81223E-09 |
| 19 | 0 | -8.0308E-03 | 3.49428E-04 | 3.0515E-10 | 5.41456E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.7766 | mm | 0.00711 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.4094 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.824 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.5207 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
