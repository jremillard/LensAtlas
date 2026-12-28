# Miniature camera lens, 5 elements, 9.99 mm, f/2.8

- lens: US10386605B2/embodiment-6
- source: US10386605B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.99
- f_number: 2.8
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing
assembly, image capturing apparatus, and electronic device comprising five-lens system having
inflection point". It has 5 elements and 10 aspheric surfaces. The focal length is 9.99 mm at f/2.8,
with a half field of 14.1 degrees.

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
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.66 / 20.4 |  |
| 2 | infinity | 1.015 | air |  |
| 3 | infinity | -0.715 | air | stop |
| 4 | 2.609 | 2.365 | 1.544 / 55.9 | element 1, asphere |
| 5 | -207.479 | 0.369 | air | asphere |
| 6 | -2.261 | 0.4 | 1.66 / 20.4 | element 2, asphere |
| 7 | -6.409 | 0.162 | air | asphere |
| 8 | 9.673 | 0.498 | 1.66 / 20.4 | element 3, asphere |
| 9 | -18.035 | 0.373 | air | asphere |
| 10 | -1.998 | 0.5 | 1.66 / 20.4 | element 4, asphere |
| 11 | -2.744 | 0.062 | air | asphere |
| 12 | 53.262 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 13 | 14.668 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.1 | 1.544 / 55.9 |  |
| 17 | infinity | 0.596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.34417 | -2.3366E-03 | -6.3911E-05 | -2.4564E-04 | 6.2732E-05 | -1.2454E-05 | 0 |
| 5 | -99 | 2.3148E-02 | -4.5544E-03 | -7.7864E-03 | 6.7844E-03 | -1.4899E-03 | 0 |
| 6 | -14.12 | 1.0681E-01 | -1.2681E-01 | 7.2326E-02 | -1.7649E-02 | 1.0804E-03 | 0 |
| 7 | -56.125 | 3.2173E-01 | -4.7007E-01 | 4.212E-01 | -2.5563E-01 | 9.7661E-02 | -1.6417E-02 |
| 8 | 28.852 | 1.2921E-01 | -3.4199E-01 | 3.6096E-01 | -2.5234E-01 | 1.0623E-01 | -1.8299E-02 |
| 9 | 38.268 | 3.6688E-03 | -1.0435E-01 | 1.0862E-01 | -2.7259E-02 | -9.4132E-03 | 4.7471E-03 |
| 10 | -3.3411 | 6.1062E-02 | -1.3799E-01 | 2.0638E-01 | -1.3279E-01 | 3.8403E-02 | -4.2489E-03 |
| 11 | -2.4406 | 3.1336E-02 | -1.3345E-02 | 2.352E-02 | -2.1049E-02 | 8.3481E-03 | -1.278E-03 |
| 12 | 89.439 | -1.4747E-01 | 1.1362E-01 | -1.0036E-01 | 4.892E-02 | -9.962E-03 | 6.6191E-04 |
| 13 | 72.024 | -1.1185E-01 | 6.6739E-02 | -4.9355E-02 | 2.3994E-02 | -6.1131E-03 | 6.3677E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.99 | mm | 0.04 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.61 | mm | 0.0769 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.19 | mm | 0.122 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -37.37 | mm | 0.299 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
