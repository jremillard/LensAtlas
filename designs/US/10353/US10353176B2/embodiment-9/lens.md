# Wide-angle lens, 6 elements, 2.03 mm, f/2.05

- lens: US10353176B2/embodiment-9
- source: US10353176B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.05
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.03 mm at f/2.05, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.076 | air | stop |
| 2 | -4.525 | 0.318 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.518 | 0.057 | air | asphere |
| 4 | 10.602 | 0.363 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.398 | -0.142 | air | asphere |
| 6 | infinity | 0.172 | air |  |
| 7 | 4.234 | 0.21 | 1.634 / 23.8 | element 3, asphere |
| 8 | 2.224 | 0.2 | air | asphere |
| 9 | -2.417 | 0.811 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.747 | 0.029 | air | asphere |
| 11 | -3.646 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 12.778 | 0.03 | air | asphere |
| 13 | 0.75 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.516 | 0.55 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0000000017882 | -3.3839E-01 | -3.8493E-01 | 1.6883E+00 | -8.1062E+00 | 0 | 0 | 0 |
| 3 | -67.961 | -1.5039E+00 | 2.8406E+00 | -6.7216E+00 | 1.1564E+01 | -1.8387E+01 | 0 | 0 |
| 4 | -70.655 | -7.7141E-01 | 3.6729E-02 | 7.6569E+00 | -6.2213E+01 | 1.8856E+02 | -2.3939E+02 | 0 |
| 5 | -1.1572 | -3.8641E-01 | 1.2828E+00 | -8.4264E+00 | 1.9705E+01 | -2.2766E+01 | 8.7325E+00 | 0 |
| 7 | -77.49 | -6.4566E-01 | 1.2122E+00 | -5.2637E+00 | 9.8294E+00 | -6.9045E+00 | 1.5475E+00 | 0 |
| 8 | -19.666 | -2.1924E-01 | -1.0522E-02 | -2.6821E-01 | 7.4509E-01 | -5.91E-01 | 1.3986E-01 | 0 |
| 9 | -13.49 | -1.3706E-01 | 4.2085E-01 | -1.4044E+00 | 2.5396E+00 | -2.1776E+00 | 8.5625E-01 | -1.241E-01 |
| 10 | -2.0312 | -1.254E-01 | 1.8432E-04 | 8.2769E-02 | -4.4507E-01 | 6.7498E-01 | -3.5335E-01 | 6.0084E-02 |
| 11 | -1 | 4.3614E-01 | -6.0225E-01 | 4.118E-01 | -1.4726E-01 | 1.8712E-02 | 2.5679E-04 | -6.6298E-05 |
| 12 | -1 | 3.4845E-01 | -5.4049E-01 | 4.1122E-01 | -1.8678E-01 | 4.962E-02 | -6.99E-03 | 3.9621E-04 |
| 13 | -2.5565 | -2.6086E-01 | 1.3477E-01 | -1.1723E-01 | 7.0546E-02 | -2.0916E-02 | 2.9608E-03 | -1.6187E-04 |
| 14 | -2.5487 | -2.0122E-01 | 1.1089E-01 | -5.2516E-02 | 1.7929E-02 | -3.9977E-03 | 4.9635E-04 | -2.5027E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.89 | mm | 0.0791 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.41 | mm | 0.0513 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
