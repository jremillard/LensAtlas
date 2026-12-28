# Miniature camera lens, 5 elements, 1.722 mm, f/1.8

- lens: US10228537B2/embodiment-4
- source: US10228537B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.722
- f_number: 1.8
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.722 mm at
f/1.8, with a half field of 42.5 degrees.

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
- Half field: 42.5002 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.011 | air | stop |
| 2 | 2.091412284 | 0.295 | 1.544 / 55.96 | element 1, asphere |
| 3 | -2.072142922 | 0 | air | asphere |
| 4 | infinity | 0.025 | air |  |
| 5 | 3.753365086 | 0.175 | 1.642 / 22.46 | element 2, asphere |
| 6 | 0.920782802 | 0.07 | air | asphere |
| 7 | 1.114168676 | 0.19 | 1.642 / 22.46 | element 3, asphere |
| 8 | 2.48013416 | 0.103 | air | asphere |
| 9 | -0.9281101 | 0.369 | 1.544 / 55.96 | element 4, asphere |
| 10 | -0.686282559 | 0.05 | air | asphere |
| 11 | 0.456205611 | 0.175 | 1.584 / 29.88 | element 5, asphere |
| 12 | 0.375080677 | 0.203 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.13 |  |
| 14 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.950723 | -1.197605E-01 | -2.435654E-01 | -1.715377E+01 | 2.747782E+02 | -2.129839E+03 | 7.687053E+03 | -1.076907E+04 |
| 3 | 9.103395 | -9.892352E-01 | 5.919625E+01 | -9.603301E+02 | 7.804978E+03 | -3.548852E+04 | 8.560111E+04 | -8.541082E+04 |
| 5 | -57.8737 | -1.054903E+00 | 4.344479E+01 | -6.054026E+02 | 4.155566E+03 | -1.62636E+04 | 3.431336E+04 | -3.105347E+04 |
| 6 | -4.98661 | -1.668044E+00 | 1.821918E+01 | -5.657275E+01 | -3.891625E+02 | 3.418535E+03 | -1.04401E+04 | 1.169574E+04 |
| 7 | -7.198296 | -1.114269E+00 | 8.343382E+00 | -1.220607E+02 | 1.244095E+03 | -6.263706E+03 | 1.414815E+04 | -1.156356E+04 |
| 8 | 14.17549 | 1.151068E+00 | -1.46516E+01 | 3.73692E+01 | 1.874445E+02 | -1.542361E+03 | 3.915368E+03 | -3.531158E+03 |
| 9 | -1.400473 | 3.587332E+00 | -1.368882E+01 | -2.983834E+01 | 4.961881E+02 | -1.77754E+03 | 2.833025E+03 | -1.790455E+03 |
| 10 | -5.053041 | -1.001727E+00 | -5.205602E+00 | 1.092455E+02 | -6.961878E+02 | 2.142875E+03 | -3.087899E+03 | 1.667098E+03 |
| 11 | -2.381832 | -1.967152E+00 | -1.501052E-01 | 2.519714E+01 | -1.171926E+02 | 2.48182E+02 | -2.524856E+02 | 9.966209E+01 |
| 12 | -1.864722 | -3.000915E+00 | 9.793078E+00 | -2.382153E+01 | 3.737966E+01 | -3.56508E+01 | 1.890907E+01 | -4.345413E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7221 | mm | 0.00689 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.956 | mm | 0.0156 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.931 | mm | 0.0154 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.961 | mm | 0.0237 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.136 | mm | 0.0251 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.852 | mm | 0.143 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5002 deg | 1.6 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, conic constants.
- **Doubtful values** `f_element2` (calculated -1.94751), `f_element3` (calculated 2.98849),
  `f_element5` (calculated -17.6458): printed focal length is at the 555 nm reference wavelength;
  the table index is a d-line value.
