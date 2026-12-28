# Wide-angle lens, 7 elements, 1.13 mm, f/2.4

- lens: US10996444B2/embodiment-7
- source: US10996444B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.13
- f_number: 2.4
- half_field_deg: 92
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 1.13 mm at f/2.4, with a half field of 92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.705 | 1.1 | 1.804 / 46.6 | element 1, asphere |
| 2 | 3.381 | 1.888 | air | asphere |
| 3 | 1.973 | 1.141 | 1.522 / 59.3 | element 2, asphere |
| 4 | 0.791 | 1.226 | air | asphere |
| 5 | -4.589 | 0.673 | 1.544 / 55.9 | element 3, asphere |
| 6 | 4.947 | 0.05 | air | asphere |
| 7 | 2.042 | 0.81 | 1.614 / 26 | element 4, asphere |
| 8 | -2.259 | 0.068 | air | asphere |
| 9 | infinity | 0.069 | air | stop |
| 10 | 3.753 | 0.609 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.591 | 0.03 | 1.485 / 53.2 | asphere |
| 12 | 0.602 | 1.21 | 1.544 / 55.9 | element 6, asphere |
| 13 | -13.267 | 0.327 | air | asphere |
| 14 | 1.713 | 1.409 | 1.515 / 60.6 | element 7, asphere |
| 15 | 8.341 | 0.44 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.1 | air |  |
| 18 | infinity | 0.25 | 1.517 / 64.2 |  |
| 19 | infinity | 0.085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.4062 | -7.7729E-05 | 0 | 0 | 0 | -2.2573E-19 | 0 |
| 2 | -0.12439 | -5.3068E-03 | 3.3875E-04 | 8.704E-06 | 0 | 5.6604E-19 | 0 |
| 3 | -1.8056 | -7.036E-03 | -1.1346E-03 | 6.1726E-05 | 4.5481E-06 | 0 | 0 |
| 4 | -0.90956 | 6.1987E-03 | -2.7334E-02 | -1.1619E-03 | 5.5878E-03 | 0 | 0 |
| 5 | 9.8522 | -4.0955E-02 | 2.9406E-02 | -8.5384E-03 | 1.9631E-03 | 0 | 0 |
| 6 | 0.58536 | 5.3427E-02 | -1.5368E-01 | 7.9239E-02 | -1.2489E-02 | -1.2735E-19 | 0 |
| 7 | -0.17982 | 1.0427E-01 | -1.5526E-01 | 5.3804E-02 | -4.9094E-03 | 4.0634E-20 | 0 |
| 8 | -23.896 | -8.0204E-03 | -1.9497E-03 | -6.5456E-02 | 7.5002E-02 | -7.4375E-21 | 0 |
| 10 | -19.521 | 1.794E-01 | -4.4694E-01 | 4.7643E-01 | -1.6612E-01 | 1.6429E-20 | 0 |
| 11 | -0.78372 | -2.0978E-01 | -4.9159E-01 | 7.8873E-01 | -6.4651E-01 | 1.8312E-01 | 0 |
| 12 | -1.8733 | 5.7822E-01 | -1.5126E+00 | 2.1178E+00 | -1.5372E+00 | 4.396E-01 | 5.9583E-24 |
| 13 | 84.781 | -1.2996E-01 | 1.0138E-01 | -4.6299E-02 | 1.0424E-02 | 1.49E-19 | 0 |
| 14 | -8.9094 | 6.6214E-02 | -1.3774E-01 | 1.2359E-01 | -6.5695E-02 | 1.8825E-02 | -2.3336E-03 |
| 15 | 15.056 | 1.6081E-01 | -1.8116E-01 | 9.4146E-02 | -2.857E-02 | 4.6007E-03 | -3.0925E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.13 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.28 | mm | 0.0502 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.88 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, focal
  lengths of the elements, aspheric terms, which surfaces belong to an element.
- Table 14 leaves cells blank for surfaces 1 to 5 without showing which. The A6 and A8 values are
  read as surfaces 2 to 5 and the A10 values as surfaces 3 to 5; this assignment was chosen by ray
  trace.
