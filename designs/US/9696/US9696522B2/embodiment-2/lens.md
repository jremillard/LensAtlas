# Wide-angle lens, 5 elements, 1.23 mm, f/2.3

- lens: US9696522B2/embodiment-2
- source: US9696522B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.23
- f_number: 2.3
- half_field_deg: 65.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 8 aspheric surfaces.
The focal length is 1.23 mm at f/2.3, with a half field of 65.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.115 | 0.85 | 1.788 / 47.5 | element 1 |
| 2 | 3.331 | 1.552 | air |  |
| 3 | 14.859 | 0.75 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.998 | 1.027 | air | asphere |
| 5 | 4.97 | 2.226 | 2.002 / 20.7 | element 3, asphere |
| 6 | 56.338 | 1.674 | air | asphere |
| 7 | infinity | 0.275 | air | stop |
| 8 | 2.65 | 1.372 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.595 | 0.07 | air | asphere |
| 10 | -0.547 | 1.081 | 1.639 / 23.5 | element 5, asphere |
| 11 | -1.437 | 0.2 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.6 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 8.8818 | 2.4637E-02 | -5.0123E-03 | 7.1385E-04 | -7.0362E-05 | 4.3423E-06 | -1.2856E-07 | 0 |
| 4 | -0.77009 | 2.364E-02 | -3.216E-03 | 3.3096E-04 | -1.5612E-04 | 1.2008E-05 | 2.2566E-07 | 0 |
| 5 | 2.0517 | 1.3783E-03 | 8.9419E-04 | -1.5171E-04 | -3.4552E-05 | 4.3874E-06 | -1.3839E-08 | -2.0729E-10 |
| 6 | -1 | 1.0858E-02 | -1.276E-03 | -3.4873E-04 | 1.4926E-04 | 3.4399E-06 | -4.3707E-16 | -8.0618E-18 |
| 8 | -21.054 | 9.661E-02 | -6.1612E-02 | -1.1153E-01 | 3.0044E-01 | -2.5518E-01 | 7.588E-02 | 0 |
| 9 | -0.86216 | 9.4525E-01 | -1.1323E+00 | 8.4846E-01 | -3.3252E-01 | 8.486E-02 | -8.6098E-03 | 0 |
| 10 | -1.9123 | 3.0429E-01 | -5.9312E-01 | 4.4429E-01 | -1.1627E-01 | 9.4345E-03 | 0 | 0 |
| 11 | -0.59991 | 8.7235E-02 | -2.4183E-02 | 1.5537E-02 | -2.8897E-03 | 5.5555E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.23 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.05 | mm | 0.0084 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 8, 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
