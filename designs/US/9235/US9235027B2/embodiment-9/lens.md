# Miniature camera lens, 6 elements, 3.75 mm, f/2.05

- lens: US9235027B2/embodiment-9
- source: US9235027B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.75 mm at f/2.05, with a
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
| 1 | infinity | -0.29 | air | stop |
| 2 | 1.534 | 0.565 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.051 | 0.124 | air | asphere |
| 4 | 7.127 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.447 | 0.277 | air | asphere |
| 6 | 10.259 | 0.379 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.646 | 0.373 | air | asphere |
| 8 | -0.866 | 0.335 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.383 | 0.04 | air | asphere |
| 10 | 1.485 | 0.495 | 1.544 / 55.9 | element 5, asphere |
| 11 | 6.937 | 0.435 | air | asphere |
| 12 | -3.041 | 0.35 | 1.535 / 55.7 | element 6, asphere |
| 13 | 5.461 | 0.3 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.097181 | 1.2723E-02 | -6.5319E-02 | 3.4532E-01 | -8.3382E-01 | 9.9958E-01 | -5.1237E-01 | 3.4762E-02 |
| 3 | 13.676 | -7.7467E-02 | -4.2461E-02 | 8.125E-01 | -2.778E+00 | 4.6506E+00 | -4.1228E+00 | 1.4459E+00 |
| 4 | -65.094 | -1.9406E-01 | 9.2884E-02 | 1.1495E+00 | -4.4863E+00 | 8.0014E+00 | -7.4642E+00 | 2.806E+00 |
| 5 | -9.9561 | -8.6036E-02 | 2.0326E-01 | -5.8608E-02 | -1.1629E-01 | 1.2346E-01 | -7.0618E-02 | 4.6475E-02 |
| 6 | -37.434 | -9.9193E-02 | 1.3634E-01 | -7.9424E-01 | 2.1258E+00 | -3.2989E+00 | 2.7911E+00 | -9.1387E-01 |
| 7 | 5.6319 | 3.7936E-03 | -9.362E-03 | -1.6839E-01 | 4.3257E-01 | -5.2821E-01 | 3.1015E-01 | -3.6032E-02 |
| 8 | -4.3577 | -8.6706E-02 | 1.1091E-01 | -1.167E-01 | 3.5863E-01 | -4.9817E-01 | 3.0172E-01 | -6.945E-02 |
| 9 | -0.63966 | -1.3442E-03 | 3.7675E-02 | 5.8662E-02 | -4.1188E-02 | 1.0262E-02 | -1.4022E-03 | 0 |
| 10 | -13.483 | 4.2093E-02 | -2.7921E-01 | 3.2127E-01 | -2.017E-01 | 6.0801E-02 | -6.8368E-03 | 1.5676E-05 |
| 11 | -5.1989 | 9.7916E-02 | -3.4097E-01 | 3.4649E-01 | -1.9913E-01 | 6.5479E-02 | -1.1346E-02 | 7.9832E-04 |
| 12 | 0.10427 | -1.1151E-01 | 2.5821E-02 | 2.9371E-02 | -1.6265E-02 | 3.4352E-03 | -3.3103E-04 | 1.1843E-05 |
| 13 | 1.1352 | -1.9302E-01 | 1.2839E-01 | -5.9264E-02 | 1.8014E-02 | -3.4922E-03 | 3.8291E-04 | -1.7595E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
