# Wide-angle lens, 9 elements, 1.03 mm, f/1.78

- lens: US10996444B2/embodiment-6
- source: US10996444B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.03
- f_number: 1.78
- half_field_deg: 95.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 9 elements and 12 aspheric surfaces. The
focal length is 1.03 mm at f/1.78, with a half field of 95.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.005 | 0.9 | 1.589 / 61.3 | element 1 |
| 2 | 2.846 | 1.881 | air |  |
| 3 | -20.606 | 0.7 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.384 | 1.074 | air | asphere |
| 5 | -4.258 | 0.65 | 1.582 / 30.2 | element 3, asphere |
| 6 | 20.964 | 0.025 | 1.485 / 53.2 | element 4, asphere |
| 7 | -66.812 | 0.812 | 1.669 / 19.5 | element 5, asphere |
| 8 | -1.937 | 0.05 | air | asphere |
| 9 | 4.564 | 0.6 | 1.544 / 55.9 | element 6, asphere |
| 10 | -3.483 | -0.049 | air | asphere |
| 11 | infinity | 0.15 | air | stop |
| 12 | 36.318 | 0.6 | 1.639 / 23.5 | element 7, asphere |
| 13 | 0.618 | 0.01 | 1.55 / 43.9 | element 8, asphere |
| 14 | 0.554 | 2.186 | 1.534 / 55.9 | element 9, asphere |
| 15 | -1.887 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -87.496 | 4.1316E-03 | -9.8884E-04 | 1.771E-03 | -6.4669E-04 | 1.0138E-04 | -5.912E-06 |
| 4 | 0.036801 | -6.471E-02 | 1.5653E-03 | -7.8353E-04 | 3.8697E-03 | -1.0039E-22 | 0 |
| 5 | -27.51 | -1.9105E-01 | 2.9897E-02 | 0 | 0 | 0 | 0 |
| 6 | 67.324 | -2.8043E-01 | 8.51E-02 | -1.3526E-02 | 1.7331E-02 | -1.0039E-22 | 0 |
| 7 | -79.706 | -9.7472E-02 | -4.0835E-03 | 4.5362E-02 | -2.4022E-02 | -1.0039E-22 | 0 |
| 8 | -1.7479 | 8.6658E-03 | -7.3984E-03 | 0 | 0 | 0 | 0 |
| 9 | 14.988 | 7.6739E-02 | 6.4635E-04 | 0 | 0 | 0 | 0 |
| 10 | -3.6771 | 2.4241E-02 | 3.7251E-03 | 0 | 0 | 0 | 0 |
| 12 | 66.624 | -7.4939E-02 | 2.8045E-02 | -4.5272E-02 | -2.1442E-03 | -6.7516E-18 | 0 |
| 13 | -0.75304 | -4.4412E-01 | 2.6518E-01 | -2.4945E-01 | 1.5972E-01 | -6.3164E-02 | 0 |
| 14 | -1.0329 | -7.1905E-01 | 1.3838E+00 | -1.7165E+00 | 1.2108E+00 | -3.4067E-01 | 0 |
| 15 | -8.9705 | -1.1487E-01 | 1.0714E-01 | -6.9071E-02 | 2.6133E-02 | -4.4781E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.02 | mm | 0.0482 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.73 | mm | 0.0298 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -0.99 | mm | 0.00792 | printed | TABLE-US-00015 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
