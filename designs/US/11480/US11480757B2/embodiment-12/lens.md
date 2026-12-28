# Telephoto lens, 3 elements, 29.33 mm, f/3.67

- lens: US11480757B2/embodiment-12
- source: US11480757B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.33
- f_number: 3.67
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length is
29.33 mm at f/3.67, with a half field of 4.9 degrees.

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
- Half field: 4.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.513 | 2.665 | 1.714 / 38.9 | element 1, asphere |
| 2 | -9.468 | 0.047 | air | asphere |
| 3 | -11.219 | 0.534 | 1.722 / 29.2 | element 2, asphere |
| 4 | 8.993 | 1.103 | air | asphere |
| 5 | -7.917 | 0.9 | 1.722 / 29.2 | element 3, asphere |
| 6 | -8.786 | -0.116 | air | asphere |
| 7 | infinity | 5.116 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 9.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.085433 | -1.9255E-04 | 3.4202E-07 | -1.7115E-06 | 1.569E-07 | -1.1743E-08 | 3.1872E-10 | 0 |
| 2 | 0 | -1.275E-03 | 3.9392E-04 | -3.6855E-05 | 2.5307E-06 | -1.2345E-07 | 3.7605E-09 | -4.957E-11 |
| 3 | 0 | -7.231E-04 | 1.5695E-04 | -2.8508E-06 | 3.0223E-08 | 0 | 0 | 0 |
| 4 | 0 | 4.0399E-04 | -3.0345E-04 | 8.2083E-06 | -3.419E-08 | 0 | 0 | 0 |
| 5 | 0 | 5.6815E-04 | -1.4298E-04 | 2.096E-05 | -7.0051E-07 | 0 | 0 | 0 |
| 6 | 0 | 9.3304E-04 | -7.576E-05 | 2.7999E-05 | -8.6447E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.33 | mm | 0.117 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.27 | mm | 0.0502 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -196.12 | mm | 1.57 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
