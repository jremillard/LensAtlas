# Telephoto lens, 4 elements, 12.56 mm, f/3.67

- lens: US11940597B2/embodiment-2
- source: US11940597B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.56
- f_number: 3.67
- half_field_deg: 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 12.56 mm at f/3.67, with a half field of 9.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.575 | air |  |
| 2 | 2.832 | 2.483 | 1.543 / 62.9 | element 1, asphere |
| 3 | -25.655 | 0.053 | air | asphere |
| 4 | 14.023 | 0.887 | 1.839 / 23.9 | element 2, asphere |
| 5 | 2.295 | 0.289 | air | asphere |
| 6 | infinity | 0.23 | air | stop |
| 7 | 5.314 | 1.067 | 1.704 / 14 | element 3, asphere |
| 8 | 10.822 | 0.239 | air | asphere |
| 9 | -17.195 | 1.1 | 1.634 / 23.8 | element 4, asphere |
| 10 | -18.835 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 4.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.019735 | 4.824E-05 | 8.7141E-05 | -6.5387E-05 | 2.4119E-05 | -2.9079E-06 | 1.389E-08 | 0 |
| 3 | 0 | 2.2265E-02 | -3.082E-02 | 3.1698E-02 | -1.501E-02 | 3.6399E-03 | -1.0996E-03 | 2.6999E-04 |
| 4 | 0 | -6.2159E-03 | -1.8168E-02 | 1.9755E-02 | -2.8225E-03 | -4.8065E-03 | 1.9661E-03 | -1.6419E-04 |
| 5 | -2.6153 | -1.6485E-03 | 4.5682E-03 | -6.7564E-03 | 4.135E-02 | -4.7894E-02 | 2.0056E-02 | -2.6443E-03 |
| 7 | 0 | 1.3535E-02 | 3.8687E-03 | -4.6318E-03 | 1.9445E-02 | -1.1619E-02 | -5.2645E-03 | 4.1752E-03 |
| 8 | 0 | 1.9683E-02 | 5.6418E-03 | 1.3306E-02 | -5.4764E-03 | 2.5689E-02 | -3.1855E-02 | 1.0095E-02 |
| 9 | 0 | -2.2471E-02 | 6.4581E-03 | -7.0628E-03 | 3.04E-02 | -2.3075E-02 | 5.5594E-03 | -6.1269E-04 |
| 10 | 0 | -1.9684E-02 | 5.0626E-04 | -1.4144E-03 | 2.3628E-03 | -1.9859E-03 | 6.9409E-04 | -9.3026E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.56 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.85 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.73 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -421.31 | mm | 3.37 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
