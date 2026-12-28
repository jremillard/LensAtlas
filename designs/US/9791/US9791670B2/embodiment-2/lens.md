# Wide-angle lens, 6 elements, 1.23 mm, f/2.38

- lens: US9791670B2/embodiment-2
- source: US9791670B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.23
- f_number: 2.38
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens, image capturing
device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.23
mm at f/2.38, with a half field of 59.5 degrees.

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
- Half field: 59.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.156 | 0.316 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.632 | 0.487 | air | asphere |
| 3 | 1.073 | 0.403 | 1.645 / 22.5 | element 2, asphere |
| 4 | 1.007 | 0.271 | air | asphere |
| 5 | infinity | -0.008 | air | stop |
| 6 | 4.609 | 0.495 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.93 | 0.093 | air | asphere |
| 8 | -13.833 | 0.697 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.059 | 0.076 | air | asphere |
| 10 | -1.344 | 0.27 | 1.645 / 22.5 | element 5, asphere |
| 11 | 1.351 | 0.04 | air | asphere |
| 12 | 0.638 | 0.8 | 1.544 / 55.9 | element 6, asphere |
| 13 | 8.813 | 0.419 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.062694 | 1.7715E-01 | -3.2289E-01 | 2.2767E-01 | -8.9832E-02 | 2.3859E-02 | -4.9108E-03 | 6.0765E-04 |
| 2 | -0.77175 | 3.7902E-01 | -8.7987E-01 | 9.4688E-01 | -5.3241E+00 | 1.2348E+01 | -1.1195E+01 | 3.523E+00 |
| 3 | 0.10203 | -4.4158E-02 | 1.412E+00 | -8.3321E+00 | 2.7021E+01 | -5.1534E+01 | 5.8472E+01 | -3.5683E+01 |
| 4 | -1.8197 | 1.0408E+00 | -1.4223E+00 | 1.0142E+02 | -1.2939E+03 | 9.2029E+03 | -3.0881E+04 | 4.0081E+04 |
| 6 | 73.347 | 4.4296E-01 | -1.5785E+01 | 3.7328E+02 | -4.9099E+03 | 3.6855E+04 | -1.452E+05 | 2.3223E+05 |
| 7 | -5.9589 | -9.4897E-01 | 7.7901E+00 | -9.8073E+01 | 7.0348E+02 | -2.8651E+03 | 6.1838E+03 | -5.351E+03 |
| 8 | 90 | 4.6803E-01 | -2.1324E+00 | 6.27E+00 | -1.3252E+01 | 2.1989E+00 | 3.5065E+01 | -3.8438E+01 |
| 9 | -0.21221 | 3.7134E-01 | -1.1087E+00 | -3.4985E+00 | 1.9532E+01 | -3.7505E+01 | 3.286E+01 | -1.0169E+01 |
| 10 | 0.92211 | 4.2203E-01 | -3.691E-01 | -4.5836E+00 | 9.2953E+00 | -7.6654E+00 | 6.7683E+00 | -3.7196E+00 |
| 11 | -42.143 | -7.3321E-01 | 2.8509E+00 | -5.6666E+00 | 5.8564E+00 | -3.0255E+00 | 5.6856E-01 | 3.4356E-02 |
| 12 | -8.2127 | 6.8748E-02 | -9.1382E-01 | 2.2292E+00 | -2.5713E+00 | 1.4212E+00 | -3.0842E-01 | 0 |
| 13 | -4.4046 | 6.6934E-01 | -1.6533E+00 | 1.9444E+00 | -1.3127E+00 | 5.0231E-01 | -1.0074E-01 | 8.2114E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.23 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.26 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.01 | mm | 0.00808 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.22 | mm | 0.00976 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
