# Miniature camera lens, 6 elements, 8.58 mm, f/2.3

- lens: US10310223B2/embodiment-6
- source: US10310223B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.58
- f_number: 2.3
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.58 mm at f/2.3, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.099 | 1.069 | 1.53 / 55.8 | element 1, asphere |
| 2 | -15.536 | -0.055 | air | asphere |
| 3 | infinity | 0.292 | air | stop |
| 4 | 10.406 | 0.33 | 1.614 / 25.6 | element 2, asphere |
| 5 | 27.933 | 0.16 | air | asphere |
| 6 | 7.764 | 0.33 | 1.639 / 23.3 | element 3, asphere |
| 7 | 2.079 | 2.3 | air | asphere |
| 8 | 6.387 | 1.2 | 1.584 / 28.2 | element 4, asphere |
| 9 | 5.131 | 0.197 | air | asphere |
| 10 | 1.874 | 0.446 | 1.53 / 55.8 | element 5, asphere |
| 11 | 3.034 | 0.986 | air | asphere |
| 12 | -8.322 | 0.686 | 1.535 / 56.3 | element 6, asphere |
| 13 | 12.687 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.045413 | 2.4096E-05 | -3.0386E-04 | 1.2119E-04 | -2.0872E-05 | 6.0428E-06 | 0 | 0 |
| 2 | 25.284 | -6.0473E-03 | 5.7351E-03 | -1.7062E-03 | 3.0941E-04 | -2.495E-05 | 0 | 0 |
| 4 | -28.352 | -1.7493E-02 | 1.6078E-02 | -8.2424E-03 | 2.3593E-03 | -4.504E-04 | 3.7254E-05 | 0 |
| 5 | -18.991 | 3.4978E-02 | -8.7681E-03 | 7.8642E-04 | -1.2627E-03 | 3.8988E-04 | -3.4714E-05 | 0 |
| 6 | 14.151 | 2.3174E-02 | -1.9431E-02 | 8.6129E-03 | -3.7045E-03 | 8.8565E-04 | -8.7489E-05 | 0 |
| 7 | -0.77307 | -2.1146E-02 | 3.571E-03 | 3.903E-04 | -4.5292E-05 | 6.036E-06 | 0 | 0 |
| 8 | 5.1123 | -8.6759E-04 | 2.0772E-03 | -4.9263E-04 | 8.129E-05 | -6.4926E-06 | 0 | 0 |
| 9 | -90 | -4.1392E-02 | 3.7114E-02 | -1.5954E-02 | 4.5916E-03 | -7.8931E-04 | 7.4246E-05 | -2.8043E-06 |
| 10 | -7.6307 | -5.4481E-02 | 3.4126E-02 | -1.1605E-02 | 2.2238E-03 | -2.3688E-04 | 1.2029E-05 | -1.8699E-07 |
| 11 | -12.795 | -2.9021E-02 | 1.499E-02 | -2.2885E-03 | -2.8294E-04 | 1.4003E-04 | -1.7144E-05 | 6.0698E-07 |
| 12 | 7.3461 | -5.1365E-02 | 3.0128E-02 | -6.9258E-03 | 9.4152E-04 | -7.2246E-05 | 2.7857E-06 | -6.5799E-08 |
| 13 | -90 | -3.7644E-02 | 1.6897E-02 | -3.4739E-03 | 4.0721E-04 | -3.1173E-05 | 2.0688E-06 | -9.6355E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.58 | mm | 0.0343 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.81 | mm | 0.214 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.55 | mm | 0.0364 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -68.93 | mm | 0.551 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.17 | mm | 0.0654 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.29 | mm | 0.0743 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
