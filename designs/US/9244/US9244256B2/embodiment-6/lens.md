# Miniature camera lens, 5 elements, 4.35 mm, f/2.04

- lens: US9244256B2/embodiment-6
- source: US9244256B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.04
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.35 mm at f/2.04, with a half field of 27.6 degrees.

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
- Half field: 27.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 9.018 | 0.408 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.969 | 0.035 | air | asphere |
| 4 | 1.143 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 0.914 | 0.458 | air | asphere |
| 6 | 10.46 | 0.64 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.498 | 0.5 | air | asphere |
| 8 | -0.546 | 0.287 | 1.639 / 23.5 | element 4, asphere |
| 9 | -0.865 | 0.035 | air | asphere |
| 10 | 1.361 | 0.362 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.518 | 0.3 | air | asphere |
| 12 | infinity | 2.7 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.87 | 9.5545E-02 | -1.7616E-01 | 2.1283E-01 | -2.0101E-01 | 9.8741E-02 | -2.2261E-02 | 0 |
| 3 | 4.8204 | 1.4182E-01 | -2.0205E-01 | 1.3056E-01 | -6.8246E-02 | 1.4479E-02 | 0 | 0 |
| 4 | -6.4281 | 1.3338E-01 | -3.6812E-01 | 4.5435E-01 | -4.2653E-01 | 2.0843E-01 | -3.9124E-02 | 0 |
| 5 | -4.5869 | 5.1134E-02 | -2.7305E-01 | 3.4453E-01 | -3.5987E-01 | 2.0319E-01 | -4.2754E-02 | 0 |
| 6 | 48.449 | -1.0557E-01 | -3.4867E-02 | -1.2199E-02 | 2.9654E-03 | 3.0703E-02 | -1.1543E-02 | 0 |
| 7 | 1.7098 | -7.3412E-02 | -1.1828E-02 | -1.3773E-02 | 5.9809E-02 | -3.3021E-02 | 6.5079E-03 | 0 |
| 8 | -2.8091 | -1.8683E-01 | 9.4081E-02 | 5.2341E-02 | -4.8243E-02 | 1.8819E-02 | -3.5679E-03 | 0 |
| 9 | -4.7336 | -1.5668E-01 | 1.0713E-01 | 3.6139E-04 | -3.9682E-02 | 2.9501E-02 | -6.4554E-03 | 0 |
| 10 | -1.899 | -2.8422E-01 | 2.9567E-01 | -2.932E-01 | 1.773E-01 | -5.8069E-02 | 9.5161E-03 | -6.0414E-04 |
| 11 | -29.917 | 5.5272E-02 | -9.8203E-02 | 4.3561E-02 | -9.5708E-03 | 2.6355E-03 | -8.9279E-04 | 1.1843E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.74 | mm | 0.0939 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
