# Miniature camera lens, 6 elements, 3.62 mm, f/2.4

- lens: US9429737B2/embodiment-7
- source: US9429737B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.4
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.62 mm at f/2.4, with a half field
of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.007 | 0.359 | 1.566 / 61.1 | element 1, asphere |
| 2 | -13.655 | -0.002 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | 5.519 | 0.33 | 1.544 / 55.9 | element 2, asphere |
| 5 | 6.617 | 0.25 | air | asphere |
| 6 | -79.462 | 0.371 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.773 | 0.261 | air | asphere |
| 8 | -0.879 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.271 | 0.03 | air | asphere |
| 10 | 1.419 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.503 | 0.315 | air | asphere |
| 12 | 2.486 | 1.091 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.733 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.3465 | -3.8058E-02 | -1.9863E-03 | -4.8107E-02 | 5.6701E-02 | -4.3625E-03 | 0 | 0 |
| 2 | -20 | -2.1436E-01 | 6.7641E-01 | -1.3026E+00 | 1.3894E+00 | -5.8702E-01 | 0 | 0 |
| 4 | -4.3709 | -2.7597E-01 | 7.8498E-01 | -1.4977E+00 | 1.4234E+00 | -6.8378E-01 | 0 | 0 |
| 5 | -37.876 | -2.4235E-01 | -1.0461E-02 | -1.2417E-02 | -2.9421E-01 | 4.4774E-01 | -2.1016E-01 | 0 |
| 6 | 3 | -1.9167E-01 | -1.3318E-01 | -3.4296E-02 | 2.3902E-01 | -2.2172E-01 | 1.8272E-01 | 0 |
| 7 | 1.4261 | -1.5389E-01 | -1.4618E-01 | 3.7483E-02 | 1.7933E-01 | -1.7409E-01 | 9.4812E-02 | 0 |
| 8 | -3.6405 | -3.7102E-01 | 4.2762E-02 | 5.6911E-01 | -6.4186E-01 | 4.6575E-01 | -1.6204E-01 | 0 |
| 9 | 1.9833 | -3.0475E-01 | 3.1175E-01 | 9.1448E-03 | -9.969E-02 | 8.9921E-02 | -2.2821E-02 | 0 |
| 10 | -10.26 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.7599 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 55.23 | mm | 0.442 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.4 | mm | 0.0592 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.73 | mm | 0.0298 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.63 | mm | 0.173 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
