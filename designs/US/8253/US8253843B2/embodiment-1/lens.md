# Miniature camera lens, 4 elements, 3.3 mm, f/2.45

- lens: US8253843B2/embodiment-1
- source: US8253843B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.45
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.3 mm at f/2.45, with
a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3473 | 0.502 | 1.544 / 56.1 | element 1, asphere |
| 2 | 6.3467 | 0.047 | air | asphere |
| 3 | infinity | 0.59 | air | stop |
| 4 | -1.47293 | 0.316 | 1.632 / 23.4 | element 2, asphere |
| 5 | -2.13658 | 0.295 | air | asphere |
| 6 | 1.68423 | 0.366 | 1.53 / 55.8 | element 3, asphere |
| 7 | 1.65909 | 0.324 | air | asphere |
| 8 | 1.14839 | 0.41 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.99042 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.659 | 1.74776E-01 | -1.50051E-01 | 2.03865E-01 | -2.50631E-01 | 0 | 0 |
| 2 | -65.9319 | -1.47749E-02 | -6.79355E-02 | -8.7198E-02 | 0 | 0 | 0 |
| 4 | 2.43333 | -1.47806E-01 | 5.32921E-01 | -5.34106E-01 | 1.18175E+00 | 0 | 0 |
| 5 | 4.1924 | -2.36922E-01 | 4.96371E-01 | -2.66505E-01 | 3.89742E-01 | 0 | 0 |
| 6 | -5.09682 | -1.62471E-01 | 7.58587E-02 | -4.22122E-02 | 6.9553E-03 | 0 | 0 |
| 7 | -13.1678 | -5.15453E-03 | -4.87077E-02 | 2.35423E-02 | -9.75276E-03 | 2.24217E-03 | -3.07996E-04 |
| 8 | -2.21724 | -5.95111E-01 | 5.76464E-01 | -3.56771E-01 | 1.20371E-01 | -1.98144E-02 | 1.25127E-03 |
| 9 | -3.88017 | -3.14734E-01 | 2.39193E-01 | -1.20334E-01 | 3.05639E-02 | -3.74267E-03 | 1.9639E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 51.41 | mm | 0.411 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -137.87 | mm | 1.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -9.1995): element focal length does not follow from
  the printed radii and 3-decimal index (weak or sensitive element); -9.20 against printed -9.1.
- **Doubtful value** `f_element3` (calculated 51.8695): element focal length does not follow from
  the printed radii and 3-decimal index (weak or sensitive element); 51.87 against 51.41.
- **Doubtful value** `f_element4` (calculated -134.598): element focal length does not follow from
  the printed radii and 3-decimal index (weak or sensitive element); -134.6 against -137.87.
