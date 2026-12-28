# Infrared lens, 6 elements, 3.59 mm, f/2.1

- lens: US10338355B2/embodiment-5
- source: US10338355B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.1
- half_field_deg: 37.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens assembly". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.59 mm at f/2.1, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.234 | air | stop |
| 2 | 1.483 | 0.25 | 1.566 / 30.2 | element 1, asphere |
| 3 | 1.17 | 0.05 | air | asphere |
| 4 | 1.352 | 0.495 | 1.536 / 56.1 | element 2, asphere |
| 5 | 9.745 | 0.282 | air | asphere |
| 6 | -16.605 | 0.629 | 1.536 / 56.1 | element 3, asphere |
| 7 | -3.813 | 0.198 | air | asphere |
| 8 | -1.03 | 0.354 | 1.634 / 20.4 | element 4, asphere |
| 9 | -2.674 | 0.05 | air | asphere |
| 10 | 1.765 | 0.615 | 1.634 / 20.4 | element 5, asphere |
| 11 | -17.351 | 0.495 | air | asphere |
| 12 | 8.584 | 0.482 | 1.584 / 28.5 | element 6, asphere |
| 13 | 1.63 | 0.492 | air | asphere |
| 14 | infinity | 0.21 | 1.508 / 64.2 |  |
| 15 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.74286 | -1.1995E-01 | 2.0237E-01 | -4.4043E-01 | 4.1968E-01 | -2.3376E-01 | 0 | 0 |
| 3 | -3.0163 | -1.4732E-01 | 7.9815E-01 | -1.6839E+00 | 1.9935E+00 | -1.0599E+00 | 0 | 0 |
| 4 | -1.4303 | -2.3673E-01 | 6.7309E-01 | -1.2528E+00 | 1.4204E+00 | -5.9898E-01 | 0 | 0 |
| 5 | 25.551 | -8.4418E-02 | -1.1305E-01 | 2.5971E-01 | -1.8064E-01 | -3.2046E-01 | 5.7104E-01 | 0 |
| 6 | 0 | -1.5607E-01 | -8.6954E-02 | 1.8492E-02 | -4.9949E-02 | -7.8841E-02 | 1.3066E-01 | 0 |
| 7 | 0.68939 | -1.501E-01 | -4.7236E-02 | -1.3634E-01 | 1.6475E-01 | -5.2127E-02 | 1.1013E-02 | 0 |
| 8 | -4.508 | -2.2875E-01 | -2.0282E-02 | 4.1416E-01 | -7.0335E-01 | 5.4232E-01 | -1.4342E-01 | 0 |
| 9 | 0.13404 | -2.5906E-01 | 2.6912E-01 | -1.8711E-02 | -1.1065E-01 | 6.5826E-02 | -9.9187E-03 | 0 |
| 10 | -13.391 | -5.8644E-02 | -1.4529E-02 | 3.0441E-02 | -2.725E-02 | 8.9939E-03 | -1.1182E-03 | 0 |
| 11 | -20 | 1.6361E-01 | -3.2934E-01 | 3.0225E-01 | -1.7372E-01 | 6.0584E-02 | -1.142E-02 | 8.7742E-04 |
| 12 | -9.8487 | -1.9881E-01 | 1.1342E-02 | 2.1691E-02 | -8.9349E-03 | 2.488E-03 | -2.6153E-04 | -3.04E-05 |
| 13 | -0.78771 | -2.6539E-01 | 1.3289E-01 | -5.78E-02 | 1.7701E-02 | -3.4036E-03 | 3.6421E-04 | -1.6662E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.78 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.08 | mm | 0.0726 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.88 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
