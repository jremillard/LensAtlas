# Miniature camera lens, 5 elements, 2.9 mm, f/2.52

- lens: US8917458B2/embodiment-9
- source: US8917458B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.52
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.52, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.029 | air | stop |
| 2 | 2.17202 | 0.436 | 1.64 / 60.1 | element 1, asphere |
| 3 | -158.5378 | 0.295 | air | asphere |
| 4 | -8.0952 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.2863 | 0.132 | air | asphere |
| 6 | 4.4714 | 0.486 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.4126 | 0.185 | air | asphere |
| 8 | 2.82499 | 0.656 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.12384 | 0.251 | air | asphere |
| 10 | 4.0545 | 0.285 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.74367 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -15.6149 | 1.49593E-01 | -3.42639E-01 | 4.71242E-01 | -7.29027E-01 | -9.42319E-02 | 0 |
| 3 | -1 | -1.32482E-01 | -1.85377E-01 | 1.54444E-01 | -4.30917E-01 | -5.79922E-03 | 0 |
| 4 | -1 | -3.43935E-01 | -2.92199E-02 | -1.0459E-02 | -4.93991E-01 | 8.66233E-01 | -2.28404E-01 |
| 5 | -33.6827 | -1.35259E-01 | -8.39685E-02 | 2.4926E-01 | -4.642E-01 | 3.75974E-01 | -8.37309E-02 |
| 6 | 3 | -1.55525E-01 | -6.99311E-02 | 2.29237E-01 | -3.88807E-01 | 2.64543E-01 | -3.43715E-02 |
| 7 | -20 | -3.38715E-01 | -5.05928E-02 | 1.49005E-01 | -6.82267E-02 | 3.63971E-02 | -1.28828E-03 |
| 8 | -10.5416 | -6.04701E-02 | 3.16166E-02 | -2.20385E-01 | 3.09543E-01 | -1.67664E-01 | 3.21657E-02 |
| 9 | -6.6184 | 7.00041E-02 | 1.1621E-01 | -1.3534E-01 | 6.31883E-02 | -1.70825E-02 | 2.40018E-03 |
| 10 | -1 | -2.29191E-01 | 6.33052E-02 | 3.24809E-02 | -1.71171E-02 | -3.78423E-03 | 1.9431E-03 |
| 11 | -4.04352 | -1.51281E-01 | 6.82547E-02 | -1.93677E-02 | 2.98847E-03 | -4.63167E-04 | 5.48916E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.94 | mm | 0.2 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
