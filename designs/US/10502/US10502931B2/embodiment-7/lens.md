# Miniature camera lens, 7 elements, 3.93 mm, f/1.7

- lens: US10502931B2/embodiment-7
- source: US10502931B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.7
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 3.93 mm at f/1.7, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.121 | 0.454 | 1.639 / 23.2 | element 1, asphere |
| 2 | -4.919 | 0.05 | air | asphere |
| 3 | 2.009 | 0.443 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.294 | 0.318 | air | asphere |
| 5 | infinity | 0.121 | air | stop |
| 6 | 2.463 | 0.712 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.977 | 0.05 | air | asphere |
| 8 | 55.728 | 0.444 | 1.671 / 19.5 | element 4, asphere |
| 9 | 3.289 | 0.364 | air | asphere |
| 10 | 5.73 | 0.449 | 1.511 / 56.8 | element 5, asphere |
| 11 | 7.93 | 0.275 | air | asphere |
| 12 | -6.925 | 0.668 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.265 | 0.271 | air | asphere |
| 14 | 12.166 | 0.451 | 1.534 / 55.9 | element 7, asphere |
| 15 | 1.129 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.932 | -1.4829E-03 | 2.6026E-03 | -4.2301E-04 | 4.0904E-05 | 0 | 0 | 0 |
| 2 | -42.229 | -4.1333E-03 | 4.3582E-03 | -1.0768E-03 | 1.3236E-04 | 0 | 0 | 0 |
| 3 | -1.2659 | -6.511E-02 | 2.1164E-02 | -1.6518E-02 | 3.7607E-03 | 0 | 0 | 0 |
| 4 | -1.0602 | -9.9337E-02 | 2.2378E-02 | -1.3467E-02 | 4.3572E-03 | 0 | 0 | 0 |
| 6 | -6.8367 | 1.1449E-02 | -2.9721E-02 | 2.3685E-03 | 5.3958E-04 | 0 | 0 | 0 |
| 7 | -90 | -2.4295E-03 | -1.0599E-01 | 8.9346E-02 | -3.5575E-02 | 5.1224E-03 | 0 | 0 |
| 8 | -27.82 | 6.6588E-02 | -1.2652E-01 | 1.1508E-01 | -5.1208E-02 | 1.0236E-02 | -5.7273E-04 | 0 |
| 9 | 3.4383 | -1.9716E-02 | 7.4464E-03 | -1.4737E-02 | 1.0061E-02 | -2.7274E-03 | 0 | 0 |
| 10 | -89.992 | -4.2053E-02 | -2.4744E-02 | 4.8701E-03 | 1.9636E-02 | -6.6914E-03 | 0 | 0 |
| 11 | -18.543 | -4.6387E-02 | -1.6792E-02 | -2.6146E-02 | 4.3531E-02 | -1.5457E-02 | 1.5506E-03 | 0 |
| 12 | 11.565 | 4.8332E-02 | 7.1987E-03 | -1.3E-01 | 1.4043E-01 | -6.484E-02 | 1.3905E-02 | -1.117E-03 |
| 13 | -5.4318 | -3.2788E-02 | 4.8089E-02 | -8.4033E-02 | 6.7015E-02 | -2.4838E-02 | 3.8886E-03 | -1.4595E-04 |
| 14 | 5.2683 | -6.7773E-02 | -7.4459E-02 | 7.423E-02 | -2.8597E-02 | 4.9408E-03 | -2.7267E-04 | -8.2399E-06 |
| 15 | -4.6409 | -8.5343E-02 | 3.1162E-02 | -7.9319E-03 | 1.31E-03 | -1.5997E-04 | 1.2962E-05 | -4.8958E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -51.11 | mm | 0.409 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.18 | mm | 0.153 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 37.82 | mm | 0.303 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
