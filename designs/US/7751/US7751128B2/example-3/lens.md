# Wide-angle lens, 3 elements, 2.43 mm, f/2.8

- lens: US7751128B2/example-3
- source: US7751128B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.8
- half_field_deg: 47.43
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle lens". It has 3 elements
and 4 aspheric surfaces. The focal length is 2.43 mm at f/2.8, with a half field of 47.43 degrees.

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
- Half field: 47.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.444 | 0.9 | 1.56384 / 60.31 | element 1 |
| 2 | 6.251 | 2.09 | air |  |
| 3 | -13.3 | 1.4 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -3.534 | 2.06 | air | asphere |
| 5 | infinity | 0.68 | air | stop |
| 6 | -6.766 | 1.25 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -1.553 | 1.5 | air | asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 9 | infinity | 1.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.57268613424E-03 | 8.91094241168E-04 | -7.22002307298E-05 | 3.05229156678E-06 |
| 4 | 0 | 9.25630859075E-03 | 6.46259022957E-04 | -9.72484623323E-05 | 6.69418858731E-06 |
| 6 | 0 | -5.42254845905E-02 | -2.40496924714E-02 | 3.08012988227E-02 | -1.55448648985E-02 |
| 7 | 0 | 1.13237005971E-02 | 6.54263204829E-04 | -3.05257360566E-03 | 3.17108372734E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.43 deg | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
