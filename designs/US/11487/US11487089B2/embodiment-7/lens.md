# Miniature camera lens, 5 elements, 3.07 mm, f/2.19

- lens: US11487089B2/embodiment-7
- source: US11487089B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.19
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.07 mm at f/2.19, with a
half field of 43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.257 | air | stop |
| 2 | 1.019 | 0.438 | 1.544 / 56 | element 1, asphere |
| 3 | 3.089 | 0.075 | air | asphere |
| 4 | -186.332 | 0.16 | 1.679 / 18.4 | element 2, asphere |
| 5 | 7.609 | 0.111 | air | asphere |
| 6 | infinity | 0.125 | air |  |
| 7 | -13.533 | 0.23 | 1.679 / 18.4 | element 3, asphere |
| 8 | -153.846 | 0.408 | air | asphere |
| 9 | -17.12 | 0.563 | 1.562 / 44.6 | element 4, asphere |
| 10 | -1.127 | 0.28 | air | asphere |
| 11 | -2.292 | 0.291 | 1.544 / 56 | element 5, asphere |
| 12 | 1.532 | 0.3 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.6099E-02 | 3.3168E-01 | -2.1492E+00 | 7.4544E+00 | -1.6735E+01 | 2.1547E+01 | -1.4224E+01 |
| 3 | 0 | -1.1607E-01 | -7.0722E-01 | 5.6563E+00 | -2.53E+01 | 7.4967E+01 | -1.3131E+02 | 9.1669E+01 |
| 4 | 0 | -7.8364E-02 | 7.5027E-01 | 2.2897E-01 | -2.8196E+00 | 1.8892E+01 | -5.6428E+01 | 5.2181E+01 |
| 5 | 0 | 3.7896E-02 | 1.448E+00 | -7.0119E+00 | 5.3732E+01 | -2.2202E+02 | 4.7319E+02 | -4.003E+02 |
| 7 | 0 | -5.3381E-01 | 1.9493E+00 | -2.1121E+01 | 1.2132E+02 | -3.194E+02 | 8.2713E-02 | 2.0385E+03 |
| 8 | 0 | -3.1215E-01 | 7.1772E-02 | -7.8918E-01 | 6.123E+00 | -2.087E+01 | 4.0356E+01 | -4.1352E+01 |
| 9 | 0 | 6.9316E-02 | -1.9258E-01 | 2.3053E-01 | -2.8722E-01 | 2.6324E-01 | -1.3898E-01 | 4.0644E-02 |
| 10 | -1 | 4.2754E-01 | -6.0775E-01 | 6.8106E-01 | -4.5022E-01 | 1.7119E-01 | -3.7427E-02 | 4.629E-03 |
| 11 | 0 | 1.2133E-01 | -6.717E-01 | 9.996E-01 | -7.2711E-01 | 3.1522E-01 | -8.6643E-02 | 1.4951E-02 |
| 12 | -1 | -3.9542E-01 | 3.0135E-01 | -2.1085E-01 | 1.2318E-01 | -5.3791E-02 | 1.5951E-02 | -2.9709E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -4.3583E+03 | 2.8799E+03 |
| 8 | 1.8931E+01 | -2.3302E+00 |
| 9 | -6.1727E-03 | 3.8113E-04 |
| 10 | -3.2284E-04 | 1.259E-05 |
| 11 | -1.4824E-03 | 6.4333E-05 |
| 12 | 3.1013E-04 | -1.3733E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.76 | mm | 0.0861 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -21.86 | mm | 0.175 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
