# Miniature camera lens, 5 elements, 4.09 mm

- lens: US8625208B2/example-5
- source: US8625208B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.09 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.699 | 0.58 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -7.058 | 0.07 | air | asphere |
| 4 | 11.931 | 0.42 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 1.752 | 0.46 | air | asphere |
| 6 | 25.807 | 0.62 | 1.54455 / 55.96 | element 3, asphere |
| 7 | -5.266 | 0.33 | air | asphere |
| 8 | -3.753 | 0.49 | 1.54455 / 55.96 | element 4, asphere |
| 9 | -1.189 | 0.51 | air | asphere |
| 10 | -0.978 | 0.33 | 1.53368 / 55.9 | element 5, asphere |
| 11 | -7.49 | 0.31 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.247 | 4.94043E-03 | -1.31594E-02 | 2.42854E-02 | 0 | 0 | 0 |
| 3 | -167.249 | 5.08501E-02 | -4.23782E-02 | 4.40312E-02 | 0 | 0 | 0 |
| 4 | 1.003 | 3.0759E-02 | -7.67965E-02 | 4.99489E-02 | -1.10357E-02 | 0 | 0 |
| 5 | 1.199 | -7.86092E-02 | 3.22268E-02 | -3.41315E-02 | 6.66634E-03 | 0 | 0 |
| 6 | 0 | -2.24071E-02 | -3.31777E-02 | 5.00376E-02 | -1.17495E-02 | 0 | 0 |
| 7 | 3.572 | -1.23349E-03 | -5.67E-02 | -1.22393E-02 | 1.80614E-02 | 0 | 0 |
| 8 | -0.144 | -8.27357E-02 | 9.56499E-02 | -1.07545E-01 | 3.4754E-02 | -1.96085E-03 | 0 |
| 9 | -0.549 | 2.51205E-02 | 7.11776E-02 | -1.90008E-02 | 2.15991E-03 | 2.98213E-04 | 0 |
| 10 | -1.967 | 4.26754E-02 | -9.40301E-03 | 1.2021E-03 | 2.45029E-04 | -5.47881E-05 | -8.08223E-07 |
| 11 | -254.86 | -2.31454E-02 | 1.98267E-03 | -9.1068E-04 | 5.45014E-05 | 1.5433E-05 | -2.59768E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
