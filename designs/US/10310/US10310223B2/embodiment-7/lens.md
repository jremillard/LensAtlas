# Miniature camera lens, 6 elements, 8.38 mm, f/2.06

- lens: US10310223B2/embodiment-7
- source: US10310223B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.38
- f_number: 2.06
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.38 mm at f/2.06, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.65 | air | stop |
| 2 | 3.421 | 1.8 | 1.544 / 55.9 | element 1, asphere |
| 3 | -26 | 0.271 | air | asphere |
| 4 | -7.315 | 0.646 | 1.639 / 23.3 | element 2, asphere |
| 5 | -4.197 | 0.1 | air | asphere |
| 6 | 18.311 | 1.124 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.219 | 0.878 | air | asphere |
| 8 | 27.971 | 1.4 | 1.639 / 23.3 | element 4, asphere |
| 9 | 40 | 0.292 | air | asphere |
| 10 | 3.984 | 0.909 | 1.544 / 55.9 | element 5, asphere |
| 11 | 22.194 | 1.189 | air | asphere |
| 12 | -6.388 | 0.417 | 1.515 / 56.5 | element 6, asphere |
| 13 | 19.537 | 0.3 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.066173 | -1.7293E-04 | -8.5768E-05 | 1.0669E-05 | -4.1118E-06 | 4.0213E-07 | 0 | 0 |
| 3 | 23.051 | -2.8444E-03 | 3.3015E-03 | -1.3521E-03 | 3E-04 | -2.5505E-05 | 0 | 0 |
| 4 | -66.201 | -1.3202E-02 | 1.872E-02 | -9.0282E-03 | 2.4405E-03 | -3.3712E-04 | 1.8339E-05 | 0 |
| 5 | -22.148 | 2.7224E-02 | -5.7739E-03 | 2.3104E-03 | -1.2372E-03 | 3.4725E-04 | -3.5372E-05 | 0 |
| 6 | -30.52 | 2.9988E-02 | -2.2067E-02 | 1.0079E-02 | -3.4264E-03 | 6.7832E-04 | -5.6245E-05 | 0 |
| 7 | -1.1495 | -2.6743E-02 | 1.2529E-02 | -4.0927E-03 | 8.1521E-04 | -5.5433E-05 | 0 | 0 |
| 8 | 88.645 | -7.188E-03 | 3.5086E-03 | -5.8003E-04 | 2.7623E-05 | 1.0164E-05 | 0 | 0 |
| 9 | -49.096 | -4.9496E-02 | 3.3758E-02 | -1.5867E-02 | 4.6573E-03 | -7.9691E-04 | 7.087E-05 | -2.2984E-06 |
| 10 | -15.629 | -3.8354E-02 | 2.9031E-02 | -1.1171E-02 | 2.2055E-03 | -2.4091E-04 | 1.3181E-05 | -2.6371E-07 |
| 11 | 58.378 | -2.3781E-02 | 1.4459E-02 | -2.4618E-03 | -2.8425E-04 | 1.4083E-04 | -1.6885E-05 | 6.8378E-07 |
| 12 | 3.4663 | -5.2045E-02 | 3.1064E-02 | -7.0262E-03 | 9.3458E-04 | -7.2199E-05 | 2.9199E-06 | -4.2038E-08 |
| 13 | 22.356 | -5.0696E-02 | 1.7755E-02 | -3.2723E-03 | 3.8954E-04 | -3.2369E-05 | 2.1307E-06 | -7.9033E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.38 | mm | 0.0335 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.26 | mm | 0.114 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 139.3 | mm | 1.11 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.3 | mm | 0.0744 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
