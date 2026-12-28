# Miniature camera lens, 5 elements, 6.26 mm, f/1.29

- lens: US12306465B2/embodiment-6
- source: US12306465B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.29
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.26 mm at
f/1.29, with a half field of 26.4 degrees.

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
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 6.597 | 1.907 | 1.544 / 56 | element 1, asphere |
| 3 | -750.5494 | 0.885 | air | asphere |
| 4 | -6.42 | 1 | 1.686 / 18.4 | element 2, asphere |
| 5 | 19.8037 | 0.734 | air | asphere |
| 6 | 3.2426 | 2.9 | 1.749 / 35.3 | element 3, asphere |
| 7 | -6.4371 | 0.179 | air | asphere |
| 8 | -4.1508 | 1 | 1.66 / 20.4 | element 4, asphere |
| 9 | -14.7125 | 0.16 | air | asphere |
| 10 | 2.512 | 0.5 | 1.669 / 19.5 | element 5, asphere |
| 11 | 1.9242 | 1.081 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.865 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.169253 | -1.06754E-03 | -4.36797E-04 | 5.70612E-05 | -7.85024E-06 | 0 | 0 |
| 3 | 50 | -1.32288E-03 | -1.04006E-03 | 3.19481E-05 | 2.77702E-07 | 0 | 0 |
| 4 | 2.71094 | 1.86457E-03 | -1.64227E-03 | 1.62237E-04 | -1.4987E-06 | 0 | 0 |
| 5 | -50 | -9.57405E-03 | -1.18487E-05 | 5.56281E-05 | -2.46946E-06 | 0 | 0 |
| 6 | -1.24186 | -4.10814E-03 | 4.71417E-04 | -4.21615E-05 | 8.73443E-07 | 0 | 0 |
| 7 | 0.670711 | 3.02751E-03 | 7.23411E-05 | -9.93011E-06 | 1.94701E-07 | 0 | 0 |
| 8 | -2.23337 | 5.40555E-03 | 2.1383E-05 | -6.36626E-06 | 2.76617E-07 | -1.47444E-08 | 0 |
| 9 | -50 | 1.58131E-02 | -1.05172E-03 | 1.19537E-04 | -1.02063E-05 | 2.24703E-08 | 0 |
| 10 | -4.33346 | 1.43772E-03 | -2.19188E-03 | 3.37608E-04 | -5.61021E-05 | 7.67677E-06 | -4.20288E-07 |
| 11 | -2.82128 | -6.73011E-03 | 2.28703E-04 | -1.29455E-04 | 1.64825E-05 | 3.53695E-07 | -9.49997E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.03 | mm | 0.0962 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.65 | mm | 0.149 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
