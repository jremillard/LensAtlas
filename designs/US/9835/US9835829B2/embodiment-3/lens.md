# Wide-angle lens, 5 elements, 1.353 mm, f/1.8

- lens: US9835829B2/embodiment-3
- source: US9835829B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.353
- f_number: 1.8
- half_field_deg: 89.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 9 aspheric surfaces. The focal length is 1.353 mm at f/1.8,
with a half field of 89.99 degrees.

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
- Half field: 89.9935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.63375 | 6.170876 | 1.565 / 58 | element 1, asphere |
| 2 | 13.16671 | 7.280717 | air |  |
| 3 | 51.25803 | 3.299971 | 1.535 / 56.3 | element 2, asphere |
| 4 | 2.4926 | 6.054966 | air | asphere |
| 5 | 9.21507 | 10 | 1.65 / 21.4 | element 3, asphere |
| 6 | 12.41776 | 0.26997 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.84092 | 2.886463 | 1.565 / 58 | element 4, asphere |
| 9 | -2.98276 | 0.05 | air | asphere |
| 10 | 83.58868 | 3.093074 | 1.65 / 21.4 | element 5, asphere |
| 11 | 9.43212 | 0.5 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 0.765964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.94756E-20 | 2.53134E-37 | 0 | 0 | 2.73003E-14 | -6.66915E-16 |
| 3 | 9.969201 | 4.68977E-05 | -4.92765E-07 | -3.49547E-09 | -8.67461E-12 | 4.03535E-13 | -1.4572E-15 |
| 4 | -0.824227 | -6.15481E-04 | 6.35197E-06 | 7.53165E-08 | -6.18924E-10 | -2.34914E-09 | 2.94267E-12 |
| 5 | -2.43075 | 2.12823E-04 | 2.12615E-06 | 1.30474E-07 | -7.98482E-10 | -3.4124E-10 | -5.3705E-13 |
| 6 | 45.300665 | 1.64567E-03 | -1.98445E-04 | 1.28754E-04 | -1.21974E-05 | 2.20435E-09 | -4.23398E-13 |
| 8 | -0.797324 | -1.60862E-03 | 3.97482E-04 | -2.22951E-04 | 7.73063E-06 | 9.20194E-18 | -1.5656E-17 |
| 9 | 0 | 5.99395E-16 | 4.47827E-24 | 0 | 0 | -9.14115E-18 | 8.2122E-18 |
| 10 | 44.089874 | -8.32874E-03 | -5.53577E-04 | -4.84292E-05 | -2.32327E-05 | -4.6166E-07 | 1.03426E-08 |
| 11 | -0.224934 | 1.82396E-03 | -6.81997E-04 | 4.79287E-05 | 5.33395E-07 | -3.37863E-07 | 1.49915E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.353 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -33.6801 | mm | 0.269 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.99954 | mm | 0.04 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.3765 | mm | 0.195 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.49742 | mm | 0.028 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.4931 | mm | 0.132 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful values** `f_element3` (calculated 24.6492), `f_element5` (calculated -16.6299): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
