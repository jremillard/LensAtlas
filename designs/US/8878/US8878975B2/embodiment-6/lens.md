# Miniature camera lens, 4 elements, 3.66 mm, f/2.5

- lens: US8878975B2/embodiment-6
- source: US8878975B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.5
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.66 mm at f/2.5, with a half field
of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.24711 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 2 | -20.1207 | 0.013 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -4.3637 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.282 | 0.763 | air | asphere |
| 6 | -2.37015 | 0.949 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.04094 | 0.33 | air | asphere |
| 8 | -9.5992 | 0.29 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.30901 | 0.4 | air | asphere |
| 10 | infinity | 0.25 | 1.517 / 64.2 |  |
| 11 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.476142 | 1.7839E-02 | -3.75378E-02 | 9.41436E-02 | -2.3412E-01 | 0 | 0 | 0 |
| 2 | -39.2342 | -3.41034E-02 | 2.01865E-02 | -1.1983E-01 | 4.01208E-02 | 0 | 0 | 0 |
| 4 | -42.3807 | 1.5346E-01 | -9.75772E-03 | -5.86636E-02 | 1.8027E-01 | 4.56526E-02 | 0 | 0 |
| 5 | 139.461 | 3.05461E-01 | -1.69222E-01 | 2.80911E-01 | 0 | 0 | 0 | 0 |
| 6 | 5.28307 | -1.87796E-02 | -2.41546E-02 | -2.51894E-02 | -1.49934E-01 | 2.94982E-01 | -1.2122E-02 | -2.54436E-01 |
| 7 | -4.37741 | -1.3164E-01 | 7.51375E-02 | -3.52012E-02 | -7.78782E-03 | 8.45028E-03 | 1.64519E-03 | -1.82607E-03 |
| 8 | 16.5131 | -7.13285E-02 | 2.71388E-02 | -1.19078E-03 | -3.52735E-04 | -8.1584E-05 | 2.54454E-05 | -1.22422E-06 |
| 9 | -8.93556 | -6.92405E-02 | 2.5161E-02 | -6.78298E-03 | 9.68004E-04 | -1.62474E-05 | -1.15174E-05 | 8.50443E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.1 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.60484): printed f2 = -4.81, but printed radii,
  thickness and n=1.640 of lens 2 give -4.60.
