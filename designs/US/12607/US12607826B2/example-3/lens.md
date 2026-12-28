# Wide-angle lens, 12 elements, 4.75 mm, f/2.8

- lens: US12607826B2/example-3
- source: US12607826B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.8
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and
image pickup apparatus". It has 12 elements and one aspheric surface. The focal length is 4.75 mm at
f/2.8, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.693 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.349 | 6.11 | air |  |
| 3 | 13.633 | 0.95 | 1.95375 / 32.3 | element 2 |
| 4 | 9.7 | 7.11 | air |  |
| 5 | -14.738 | 0.95 | 1.883 / 40.8 | element 3 |
| 6 | 46.991 | 2.6 | air |  |
| 7 | -30.443 | 3.65 | 2.00069 / 25.5 | element 4 |
| 8 | -12.138 | 0.87 | air |  |
| 9 | -10.704 | 1.5 | 1.58313 / 59.4 | element 5 |
| 10 | -13.292 | 2 | air | asphere |
| 11 | infinity | 13 | 2.001 / 29.1 |  |
| 12 | infinity | 3 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 25.744 | 0.7 | 1.90043 / 37.4 | element 6 |
| 15 | 10.952 | 3.8 | 1.54072 / 47.2 | element 7 |
| 16 | -17.073 | 0.25 | air |  |
| 17 | infinity | 12 | 2.001 / 29.1 |  |
| 18 | infinity | 2.4 | air |  |
| 19 | 15.444 | 3.33 | 1.43875 / 94.7 | element 8 |
| 20 | -13.632 | 0.2 | air |  |
| 21 | -17.826 | 0.85 | 1.83481 / 42.7 | element 9 |
| 22 | 13.68 | 4.08 | 1.497 / 81.5 | element 10 |
| 23 | -20.838 | 0.3 | air |  |
| 24 | 21.402 | 0.75 | 1.90043 / 37.4 | element 11 |
| 25 | 10.309 | 6.04 | 1.497 / 81.5 | element 12 |
| 26 | -26.154 | 13.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.30637E-05 | -1.6101E-07 | 1.57831E-09 | -2.84708E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
