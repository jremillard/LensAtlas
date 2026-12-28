# Wide-angle lens, 6 elements, 3.305 mm, f/2.28

- lens: US10054791B2/example-7
- source: US10054791B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.305
- f_number: 2.28
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 3.305 mm at f/2.28, with a half field of
61.5 degrees.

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
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3758 | 1.01 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 3.3668 | 2.494 | air | asphere |
| 3 | -14.4473 | 2.185 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.4876 | 1.59 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | 8.9451 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 6.8588 | 1.945 | air |  |
| 8 | 9.4375 | 2.351 | 1.61881 / 63.85 | element 4, asphere |
| 9 | -7.124 | 0.155 | air | asphere |
| 10 | 7.2603 | 3.527 | 1.61881 / 63.85 | element 5, asphere |
| 11 | -5.7164 | 0.58 | air | asphere |
| 12 | -4.3444 | 1.03 | 1.92286 / 18.9 | element 6 |
| 13 | -29.176 | 2.9218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0327202 | -5.923333E-05 | 1.6622778E-06 | 1.0397916E-07 | 2.7050247E-10 | -3.6932844E-11 | -2.2402612E-12 |
| 2 | -0.01980039 | -2.8689402E-04 | 2.1692241E-05 | -2.6848899E-06 | -1.0428372E-06 | -2.4352323E-08 | 1.2497274E-08 |
| 3 | 3.9694277 | -2.2924366E-05 | -1.472449E-04 | 3.3461636E-05 | -2.5150332E-06 | -4.6174102E-08 | 1.9894415E-08 |
| 4 | -3.9099924 | -1.362111E-04 | 3.5068758E-05 | 7.3135983E-06 | -2.1791514E-06 | 1.9558743E-07 | 2.1777333E-08 |
| 8 | -3.3612553 | 3.4471265E-04 | -9.7181061E-05 | -2.5002782E-06 | -1.5481362E-06 | 8.3508545E-09 | -1.4760971E-08 |
| 9 | -1.066531916 | -1.0428498E-04 | -5.3405254E-05 | 1.130641E-07 | -8.0820586E-07 | 1.6002736E-09 | -9.9924589E-10 |
| 10 | -0.5894657 | -4.2462103E-05 | -4.4621273E-06 | 7.909111E-07 | 2.0366571E-08 | 2.4018607E-08 | -5.6182023E-09 |
| 11 | -0.03122356 | 1.7926632E-05 | 1.3281746E-05 | 6.4964412E-07 | -4.0400932E-08 | 5.8714236E-09 | -5.5298781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3052 | mm | 0.0132 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
