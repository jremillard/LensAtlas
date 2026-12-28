# Miniature camera lens, 7 elements, 5.89 mm, f/2.3

- lens: US10324272B2/embodiment-2
- source: US10324272B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.89
- f_number: 2.3
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.89 mm at f/2.3, with a half field of 21.8 degrees.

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
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.639 | air | stop |
| 2 | 1.634 | 1.12 | 1.544 / 56 | element 1, asphere |
| 3 | 175.187 | 0.117 | air | asphere |
| 4 | 15.805 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.92 | 0.306 | air | asphere |
| 6 | 26.089 | 0.383 | 1.544 / 56 | element 3, asphere |
| 7 | 15.227 | 0.18 | air | asphere |
| 8 | -10.643 | 0.655 | 1.639 / 23.5 | element 4, asphere |
| 9 | -24.919 | 0.052 | air | asphere |
| 10 | -63.172 | 0.935 | 1.583 / 30.2 | element 5, asphere |
| 11 | -11.637 | 0.645 | air | asphere |
| 12 | -14.64 | 0.261 | 1.544 / 56 | element 6, asphere |
| 13 | 4.049 | 0.171 | air | asphere |
| 14 | -51.045 | 0.515 | 1.639 / 23.5 | element 7, asphere |
| 15 | -23.27 | 0.2 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1117 | 7.1118E-03 | -6.239E-03 | 1.462E-02 | -1.0119E-02 | 3.4763E-03 | 0 | 0 |
| 3 | 90 | -1.3279E-02 | -3.0305E-03 | 1.9792E-01 | -3.3418E-01 | 2.3455E-01 | -6.3038E-02 | 0 |
| 4 | -73.778 | -1.0228E-01 | 1.9558E-01 | 1.3328E-01 | -5.4973E-01 | 4.8326E-01 | -1.5111E-01 | 0 |
| 5 | -4.3908 | -5.4633E-02 | 2.9085E-01 | -6.2387E-02 | -1.1875E-01 | 8.6366E-02 | 0 | 0 |
| 6 | -90 | -2.6325E-02 | 7.7658E-02 | 1.2416E-01 | -2.3898E-01 | 1.5005E-01 | -3.8373E-02 | 0 |
| 7 | 33.937 | -2.4901E-02 | 3.9355E-02 | 6.4216E-02 | -1.2873E-01 | 7.8054E-02 | -2.4073E-02 | 0 |
| 8 | 68.985 | -3.1142E-02 | 8.2221E-03 | 4.286E-03 | -4.9774E-04 | 0 | 0 | 0 |
| 9 | -16.766 | 1.3429E-02 | 1.2215E-03 | 9.819E-04 | 1.3405E-03 | 0 | 0 | 0 |
| 10 | 82.704 | 5.2861E-03 | 4.477E-03 | 1.1306E-03 | -1.2579E-04 | 0 | 0 | 0 |
| 11 | 35.947 | -1.997E-02 | 2.0401E-03 | 1.5536E-03 | -7.4957E-05 | 0 | 0 | 0 |
| 12 | 49.847 | -1.5894E-01 | -2.8627E-02 | 7.824E-02 | -3.5285E-02 | 3.249E-03 | 1.6216E-03 | -3.4136E-04 |
| 13 | 1.4468 | -1.9281E-01 | 3.993E-02 | 3.2058E-02 | -2.7472E-02 | 8.8365E-03 | -1.3765E-03 | 8.676E-05 |
| 14 | -90 | -9.5274E-02 | 9.4441E-02 | -4.9274E-02 | 1.3949E-02 | -2.3331E-03 | 2.2428E-04 | -9.3757E-06 |
| 15 | 90 | -7.4727E-02 | 6.8192E-02 | -3.22E-02 | 8.0756E-03 | -1.1629E-03 | 9.25E-05 | -3.1172E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -68.07 | mm | 0.545 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.62 | mm | 0.237 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.29 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 66.49 | mm | 0.532 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
