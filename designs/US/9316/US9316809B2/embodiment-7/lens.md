# Miniature camera lens, 4 elements, 2.73 mm, f/2.45

- lens: US9316809B2/embodiment-7
- source: US9316809B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.45
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.73 mm at f/2.45, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.189 | 0.373 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.565 | 0.002 | air | asphere |
| 3 | infinity | 0.295 | air | stop |
| 4 | -1.304 | 0.301 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.99 | 0.476 | air | asphere |
| 6 | -1.332 | 0.261 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.859 | 0.11 | air | asphere |
| 8 | 0.839 | 0.869 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.136 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1432 | 6.8974E-02 | 4.8658E-02 | -2.0737E-01 | -3.7613E-01 | -7.6563E-01 | -2.4506E+00 | -4.4067E+00 |
| 2 | -90 | 3.295E-02 | -2.1958E+00 | 1.4443E+01 | -5.2107E+01 | 6.3495E+01 | -1.0796E-01 | 2.193E-02 |
| 4 | -5.9923 | -1.0662E-01 | -1.7749E-01 | -6.8064E-01 | -2.4641E+00 | 2.1228E+01 | -4.1081E+01 | 1.5163E-01 |
| 5 | -30.026 | 1.2026E-01 | -4.124E-02 | 2.9738E-01 | -4.303E-02 | -3.4453E-01 | -6.663E-02 | 8.982E-01 |
| 6 | -31.479 | 3.575E-01 | -5.8625E-01 | 5.8878E-01 | -4.2442E-01 | 1.8468E-01 | -3.8528E-02 | -3.1857E-03 |
| 7 | -1 | 7.0281E-03 | -1.5258E-02 | 3.0846E-02 | -1.902E-02 | 2.0591E-03 | -1.2067E-03 | 6.3612E-04 |
| 8 | -6.4689 | -3.9319E-02 | -1.2935E-01 | 1.3429E-01 | -5.9597E-02 | 1.4956E-02 | -2.1202E-03 | 1.3415E-04 |
| 9 | -3.9816 | -4.7913E-02 | -1.4618E-02 | 1.9491E-02 | -8.8148E-03 | 2.2571E-03 | -3.5511E-04 | 2.6712E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.18 | mm | 0.0574 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
