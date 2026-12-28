# Miniature camera lens, 5 elements, 1.89 mm, f/2.4

- lens: US9036274B2/embodiment-9
- source: US9036274B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 2.4
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.89 mm at f/2.4, with a
half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.057 | 0.277 | 1.514 / 56.8 | element 1, asphere |
| 3 | 3.165 | 0.102 | air | asphere |
| 4 | -40.883 | 0.22 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.261 | 0.064 | air | asphere |
| 6 | 3.203 | 0.382 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.03 | 0.199 | air | asphere |
| 8 | -0.485 | 0.24 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.622 | 0.03 | air | asphere |
| 10 | 0.586 | 0.24 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.473 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.13182 | 4.2012E-02 | 5.1113E-01 | -1.8422E+00 | 2.7855E+00 | -9.8802E+00 | -1.161E+01 | 3.7031E+00 |
| 3 | -25.381 | -3.5972E-02 | 2.7515E-02 | 9.4271E-01 | -4.2968E+00 | 7.0708E+00 | 1.6109E+00 | 0 |
| 4 | -19.405 | -7.8978E-01 | 8.8031E-02 | 1.6001E+00 | -7.5918E+00 | -3.3849E+00 | -2.3903E+00 | 0 |
| 5 | -20.441 | -8.4489E-01 | 1.9961E-01 | -6.2181E-01 | -1.6848E+00 | -3.1747E+00 | 2.4239E+00 | 0 |
| 6 | -71.686 | -3.9244E-01 | -7.284E-01 | -2.9056E-01 | 8.4784E-01 | 9.1783E-01 | -1.7672E+00 | 0 |
| 7 | -0.24659 | -1.2426E-01 | 4.9261E-01 | -7.1571E-01 | 9.5381E-01 | 3.4176E+00 | 1.2041E+00 | 0 |
| 8 | -3.048 | -3.337E-01 | -4.8564E-01 | 1.8523E+00 | -8.7791E-01 | 2.0027E+00 | 2.5977E+00 | -4.7001E+00 |
| 9 | -0.86551 | 6.4475E-01 | -8.4627E-01 | 3.4763E-01 | 7.8004E-01 | 2.3063E-01 | -1.0771E-01 | 2.5044E-01 |
| 10 | -6.2122 | -4.8907E-01 | 1.1022E-01 | -1.2076E-01 | -7.8298E-03 | 1.0663E-01 | 1.611E-01 | 0 |
| 11 | -4.25 | -3.0487E-01 | 1.3834E-01 | -6.7214E-02 | 5.7047E-03 | 3.1044E-03 | 3.5523E-04 | -1.2647E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.04 | mm | 0.136 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -10.7512): printed -10.2 not given by the printed R,
  t, n (calc -10.75); no misreading.
- **Doubtful value** `f_element5` (calculated -17.5127): printed -17.04, calc -17.51; weak steep
  meniscus, table rounding.
