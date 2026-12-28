# Camera lens, 6 elements, 10.14 mm, f/2.2

- lens: US10310223B2/embodiment-9
- source: US10310223B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.14
- f_number: 2.2
- half_field_deg: 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 10.14 mm at f/2.2, with a half field of 15.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.686 | 1.54 | 1.535 / 55.8 | element 1, asphere |
| 2 | 34.347 | 0.186 | air | asphere |
| 3 | infinity | 0.163 | air | stop |
| 4 | -11.215 | 0.363 | 1.639 / 23.3 | element 2, asphere |
| 5 | -4.34 | 0.104 | air | asphere |
| 6 | -35.337 | 0.28 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.142 | 2.773 | air | asphere |
| 8 | -26.193 | 0.732 | 1.639 / 23.3 | element 4, asphere |
| 9 | -8.77 | 0.032 | air | asphere |
| 10 | 9.855 | 0.342 | 1.544 / 55.9 | element 5, asphere |
| 11 | -556.656 | 0.196 | air | asphere |
| 12 | -6.21 | 0.35 | 1.535 / 55.8 | element 6, asphere |
| 13 | 9.575 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 1.583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.014656 | -9.5998E-04 | 2.0883E-04 | -3.8823E-05 | -1.4823E-05 | 2.2329E-06 | 0 | 0 |
| 2 | -90 | -3.6922E-03 | 3.4614E-03 | -1.3235E-03 | 2.8182E-04 | -2.1825E-05 | 0 | 0 |
| 4 | -89.898 | -7.5437E-03 | 1.9483E-02 | -9.052E-03 | 2.4195E-03 | -3.3174E-04 | 2.1139E-05 | 0 |
| 5 | -21.478 | 2.8669E-02 | -5.5008E-03 | 2.3326E-03 | -1.2158E-03 | 3.309E-04 | -2.5592E-05 | 0 |
| 6 | 90 | 2.5433E-02 | -2.2715E-02 | 1.0174E-02 | -3.2308E-03 | 6.9692E-04 | -6.8153E-05 | 0 |
| 7 | -0.4408 | -2.2266E-02 | 1.1786E-02 | -3.4264E-03 | 1.0127E-03 | -2.4616E-05 | 0 | 0 |
| 8 | -90 | -1.8865E-03 | -1.38E-03 | -7.4223E-04 | 7.9994E-05 | -3.154E-06 | 0 | 0 |
| 9 | 13.249 | -5.6816E-02 | 3.5102E-02 | -1.6051E-02 | 4.5688E-03 | -7.9722E-04 | 7.3209E-05 | -2.2712E-06 |
| 10 | -90 | -8.1014E-02 | 3.2731E-02 | -1.1333E-02 | 2.2587E-03 | -2.3317E-04 | 1.2561E-05 | -1.8546E-07 |
| 11 | 90 | -3.142E-02 | 1.5149E-02 | -2.2372E-03 | -2.771E-04 | 1.4028E-04 | -1.7116E-05 | 6.445E-07 |
| 12 | 5.0805 | -4.4107E-02 | 3.1597E-02 | -6.9997E-03 | 9.2855E-04 | -7.3078E-05 | 2.7954E-06 | 1.0354E-08 |
| 13 | -67.335 | -3.3969E-02 | 1.3112E-02 | -3.0612E-03 | 4.4093E-04 | -2.922E-05 | 1.9056E-06 | -1.9328E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.14 | mm | 0.0406 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.86 | mm | 0.0869 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.31 | mm | 0.162 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.81 | mm | 0.142 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
