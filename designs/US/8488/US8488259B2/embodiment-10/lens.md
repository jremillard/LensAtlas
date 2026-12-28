# Miniature camera lens, 5 elements, 4.2 mm, f/2.45

- lens: US8488259B2/embodiment-10
- source: US8488259B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.45
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.2 mm at f/2.45, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.252 | air | stop |
| 2 | 1.47191 | 0.683 | 1.544 / 55.9 | element 1, asphere |
| 3 | -80.7305 | 0.068 | air | asphere |
| 4 | 17.9255 | 0.261 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.54462 | 0.226 | air | asphere |
| 6 | infinity | 0.261 | air |  |
| 7 | -6.5536 | 0.317 | 1.634 / 23.8 | element 3, asphere |
| 8 | -8.1701 | -0.094 | air | asphere |
| 9 | infinity | 0.449 | air |  |
| 10 | -2.46774 | 0.657 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.8519 | -0.425 | air | asphere |
| 12 | infinity | 0.749 | air |  |
| 13 | -3.3729 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 14 | 1.56157 | 0.5 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.94912 | 2.24598E-01 | -1.75034E-01 | 1.29145E-01 | -2.5679E-02 | -5.33633E-02 | 5.77347E-03 |
| 3 | 90 | -2.3171E-02 | 5.00413E-02 | -1.89335E-01 | 2.46953E-01 | -3.59568E-01 | 1.99807E-01 |
| 4 | 71.2118 | -5.82451E-03 | 3.07208E-02 | 1.86457E-01 | -6.83428E-01 | 6.80366E-01 | -2.00362E-01 |
| 5 | 4.48426 | -1.28013E-02 | 5.07716E-02 | 1.30319E-01 | -3.71927E-01 | 3.11506E-01 | -3.32735E-03 |
| 7 | -47.8291 | -2.00349E-01 | -1.46295E-01 | 2.58954E-01 | -1.83764E-01 | 5.77426E-02 | 0 |
| 8 | 50 | -1.17246E-01 | -9.11992E-02 | 1.33925E-01 | -4.10641E-02 | 1.52543E-02 | 0 |
| 10 | 2.01179 | -2.2727E-02 | 9.23563E-02 | -1.71428E-01 | 1.97411E-01 | -9.54207E-02 | 1.73535E-02 |
| 11 | -3.04635 | -1.02892E-01 | 1.15435E-01 | -8.6951E-02 | 4.34388E-02 | -9.82896E-03 | 6.09132E-04 |
| 13 | -43.8728 | -3.09564E-03 | -2.13157E-02 | 8.24732E-03 | -5.89019E-04 | -1.18677E-04 | 1.53546E-05 |
| 14 | -12.8054 | -5.28365E-02 | 1.27531E-02 | -4.09172E-03 | 9.51346E-04 | -1.30875E-04 | 8.33593E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -56.55 | mm | 0.452 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
