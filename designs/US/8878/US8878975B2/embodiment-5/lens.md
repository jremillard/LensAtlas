# Miniature camera lens, 4 elements, 3.62 mm, f/2.27

- lens: US8878975B2/embodiment-5
- source: US8878975B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.27
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.62 mm at f/2.27, with a half field
of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.38794 | 0.64 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.9966 | 0 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -3.2805 | 0.28 | 1.64 / 23.3 | element 2, asphere |
| 5 | 16.5887 | 0.296 | air | asphere |
| 6 | infinity | 0.434 | air |  |
| 7 | -4.1984 | 0.79 | 1.544 / 55.9 | element 3, asphere |
| 8 | -1.47587 | 0.589 | air | asphere |
| 9 | -2.89391 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 10 | 2.30905 | 0.3 | air | asphere |
| 11 | infinity | 0.25 | 1.517 / 64.2 |  |
| 12 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.52331 | 2.72518E-01 | -2.66822E-01 | 2.20492E-01 | -1.46094E-01 | -4.2415E-03 | 9.02792E-03 | 3.27407E-11 |
| 2 | -15.8295 | 7.43611E-02 | -1.23931E-01 | -3.32598E-02 | 4.20888E-01 | -7.10684E-01 | 3.64494E-01 | 8.91393E-12 |
| 4 | 0 | 3.22887E-01 | -4.32594E-01 | 1.09093E+00 | -2.37568E+00 | 3.31554E+00 | -1.94668E+00 | -9.28251E-12 |
| 5 | -9.03589 | 3.09443E-01 | -2.42859E-01 | 4.24242E-01 | -2.0077E-01 | -1.76075E-01 | 2.88966E-01 | 4.50602E-12 |
| 7 | -0.962813 | -3.91769E-02 | -6.58919E-02 | -1.11138E-02 | 6.75164E-02 | -6.05388E-02 | 1.91192E-03 | 7.04684E-11 |
| 8 | -6.90848 | -2.02521E-01 | 1.59821E-01 | -1.48485E-01 | 8.18182E-02 | -2.00601E-02 | 1.06233E-03 | 2.51624E-04 |
| 9 | 0.157381 | -2.06699E-01 | 8.00396E-02 | 7.62068E-04 | -5.48009E-03 | 1.15976E-03 | -8.1439E-05 | 0 |
| 10 | -15.6699 | -1.21208E-01 | 5.35518E-02 | -1.77558E-02 | 3.81609E-03 | -4.9745E-04 | 2.79804E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
