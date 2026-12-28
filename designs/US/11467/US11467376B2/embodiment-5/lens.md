# Telephoto lens, 3 elements, 28.19 mm, f/3.52

- lens: US11467376B2/embodiment-5
- source: US11467376B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.19
- f_number: 3.52
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 2 aspheric surfaces. The
focal length is 28.19 mm at f/3.52, with a half field of 5.1 degrees.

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
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.823 | 1.718 | 1.835 / 42.7 | element 1 |
| 2 | 24.292 | 0.093 | air |  |
| 3 | 16.164 | 0.7 | 1.847 / 23.8 | element 2 |
| 4 | 7.483 | 1.901 | air |  |
| 5 | -6.6 | 0.839 | 1.545 / 56.1 | element 3, asphere |
| 6 | -5.984 | -1 | air | asphere |
| 7 | infinity | 6 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.559 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -9.3986E-04 | -2.5248E-04 | 9.7614E-05 | -1.7943E-05 | 1.9005E-06 | -1.0519E-07 | 2.3665E-09 |
| 6 | 0 | -3.1678E-04 | -2.1229E-04 | 7.8652E-05 | -1.3553E-05 | 1.3451E-06 | -6.9883E-08 | 1.4798E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.19 | mm | 0.113 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.19 | mm | 0.106 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.09 | mm | 0.137 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 79.49 | mm | 0.636 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
