# Telephoto lens, 3 elements, 27.53 mm, f/3.32

- lens: US11480757B2/embodiment-3
- source: US11480757B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.53
- f_number: 3.32
- half_field_deg: 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
27.53 mm at f/3.32, with a half field of 5.3 degrees.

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
- Half field: 5.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.805 | 1.259 | 1.623 / 25.7 | element 1, asphere |
| 2 | 22.902 | 0.119 | air | asphere |
| 3 | 11.177 | 1.312 | 1.642 / 21.8 | element 2, asphere |
| 4 | 4.15 | 1.157 | air | asphere |
| 5 | 17.719 | 1.283 | 1.804 / 46.6 | element 3 |
| 6 | -34.929 | -0.189 | air |  |
| 7 | infinity | 5.189 | air | stop |
| 8 | infinity | 13.007 | 1.676 / 51.4 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.38718 | -3.795E-04 | -1.8712E-04 | 2.7E-05 | -1.8557E-06 | 5.1445E-08 | -4.3754E-10 | 0 |
| 2 | 0 | -5.3294E-03 | 7.5432E-04 | -1.3298E-05 | -4.3561E-06 | 3.5966E-07 | -1.1594E-08 | 1.4445E-10 |
| 3 | 0 | -7.6402E-03 | 1.3065E-03 | -8.4048E-05 | 7.3212E-07 | 1.7727E-07 | -8.8439E-09 | 1.3832E-10 |
| 4 | 0 | -5.1541E-03 | 5.1336E-04 | -8.8447E-05 | 9.8197E-06 | -7.6982E-07 | 3.5066E-08 | -7.3391E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.53 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.43 | mm | 0.147 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.09 | mm | 0.0887 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.78 | mm | 0.118 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
