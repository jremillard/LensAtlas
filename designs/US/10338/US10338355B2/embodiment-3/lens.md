# Infrared lens, 4 elements, 4.94 mm, f/2.25

- lens: US10338355B2/embodiment-3
- source: US10338355B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.94
- f_number: 2.25
- half_field_deg: 33.2
- wavelength_um: 0.93
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens assembly". It has 4 elements
and 8 aspheric surfaces. The focal length is 4.94 mm at f/2.25, with a half field of 33.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.93 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.387 | air | stop |
| 2 | 1.751 | 0.745 | 1.535 / 55.9 | element 1, asphere |
| 3 | 6.589 | 0.725 | air | asphere |
| 4 | -2.982 | 0.432 | 1.634 / 20.4 | element 2, asphere |
| 5 | -4.433 | 0.323 | air | asphere |
| 6 | -2.679 | 0.974 | 1.567 / 30.2 | element 3, asphere |
| 7 | -1.015 | 0.081 | air | asphere |
| 8 | -3.666 | 0.978 | 1.502 / 56.5 | element 4, asphere |
| 9 | 1.737 | 1 | air | asphere |
| 10 | infinity | 0.175 | 1.509 / 64.2 |  |
| 11 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.68015 | 2.3664E-02 | -8.9769E-03 | 3.5729E-02 | -4.8855E-02 | 3.5124E-02 | -1.096E-02 | 0 |
| 3 | -4.395 | -3.1298E-05 | 1.1523E-03 | -2.2589E-02 | 1.9124E-02 | -1.1649E-02 | 0 | 0 |
| 4 | 3.3612 | -6.4709E-02 | 6.1048E-02 | -1.7787E-01 | 1.6688E-01 | -5.0134E-02 | 0 | 0 |
| 5 | -90 | -1.6932E-01 | 2.4655E-01 | -3.0622E-01 | 2.135E-01 | -8.2031E-02 | 1.8187E-02 | 0 |
| 6 | 2.7145 | -1.544E-02 | 3.495E-02 | 4.4681E-02 | -8.525E-02 | 3.339E-02 | -8.2519E-04 | 0 |
| 7 | -4.2883 | -1.7617E-01 | 2.0381E-01 | -1.5636E-01 | 9.2674E-02 | -4.0572E-02 | 1.0385E-02 | -1.0922E-03 |
| 8 | 1.9604 | 3.36E-02 | -3.3549E-03 | -1.7894E-03 | 2.0933E-04 | 7.6603E-05 | -1.5038E-06 | 0 |
| 9 | -12.947 | -2.7765E-02 | -2.0581E-03 | 4.5118E-03 | -1.9228E-03 | 3.9125E-04 | -3.9968E-05 | 1.657E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.25 | mm | 0.13 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
