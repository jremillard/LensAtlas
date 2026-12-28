# Wide-angle lens, 5 elements, 2.783 mm, f/2

- lens: US9823450B2/embodiment-3
- source: US9823450B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.783
- f_number: 2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 6 aspheric surfaces. The focal length is 2.783 mm at f/2,
with a half field of 55 degrees.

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
- Half field: 54.999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.81294743 | 3.194 | 1.578 / 66.93 | element 1 |
| 2 | 2.357341175 | 4.574 | air |  |
| 3 | 7.431075601 | 0.676 | 1.71 / 51.81 | element 2 |
| 4 | -5.342353766 | 0 | air |  |
| 5 | infinity | 1.923 | air | stop |
| 6 | -6.862068694 | 0.509 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.264139563 | 0.05 | air | asphere |
| 8 | 4.853293566 | 3.032 | 1.564 / 57.97 | element 4, asphere |
| 9 | -2.600870126 | 0.05 | air | asphere |
| 10 | 16.65778524 | 1.183 | 1.54 / 57.42 | element 5, asphere |
| 11 | 125.1914473 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.13 |  |
| 13 | infinity | 1.826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.21471 | -2.689883E-02 | -1.111771E-03 | 7.281742E-04 | -1.663295E-04 |
| 7 | -0.06779154 | -2.321512E-02 | 2.420298E-03 | -2.131987E-04 | 1.782231E-06 |
| 8 | 0.8697774 | -9.447597E-03 | 9.475541E-04 | -5.360386E-05 | 1.585235E-06 |
| 9 | -1.002601 | -3.627734E-04 | 3.998158E-05 | -1.719E-06 | 7.626333E-06 |
| 10 | 9.746906 | 1.622002E-04 | 5.384724E-05 | -9.622636E-06 | -9.969486E-08 |
| 11 | 1268.149 | 7.239464E-04 | -2.249023E-04 | 2.705436E-05 | 2.072634E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.783 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.152 | mm | 0.0412 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.458 | mm | 0.0357 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.941 | mm | 0.0315 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 35.36 | mm | 0.283 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -3.97437): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
