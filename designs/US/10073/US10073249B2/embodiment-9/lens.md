# Miniature camera lens, 6 elements, 2.81 mm, f/2

- lens: US10073249B2/embodiment-9
- source: US10073249B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 2.81 mm at f/2, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.814 | 0.459 | 1.544 / 56 | element 1, asphere |
| 2 | -27.895 | 0.253 | air | asphere |
| 3 | infinity | -0.12 | air | stop |
| 4 | 1.948 | 0.306 | 1.544 / 56 | element 2, asphere |
| 5 | 3.188 | 0.345 | air | asphere |
| 6 | 280.25 | 0.25 | 1.53 / 55.8 | element 3, asphere |
| 7 | -6.724 | 0.1 | air | asphere |
| 8 | -2.844 | 0.733 | 1.544 / 56 | element 4, asphere |
| 9 | -0.958 | 0.1 | air | asphere |
| 10 | -0.772 | 0.552 | 1.535 / 55.8 | element 5, asphere |
| 11 | -0.787 | 0.03 | air | asphere |
| 12 | 3.294 | 0.633 | 1.634 / 23.8 | element 6, asphere |
| 13 | 0.907 | 0.55 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.154 | -5.2316E-03 | 3.0817E-03 | 8.1166E-03 | 4.9444E-03 | -1.9391E-03 | 0 | 0 |
| 2 | -50 | 1.133E-02 | 3.0045E-02 | 1.4515E-02 | 3.0274E-02 | 9.0698E-05 | 0 | 0 |
| 4 | 0.081342 | -1.3613E-02 | 1.119E-01 | -1.8261E-01 | 1.8946E-01 | 5.1214E-01 | -8.4253E-01 | 0 |
| 5 | -18.995 | 2.4942E-02 | -5.4764E-01 | 1.986E+00 | -5.0755E+00 | 6.649E+00 | -3.7835E+00 | 0 |
| 6 | 1 | -2.9929E-01 | 4.3146E-01 | -3.4614E+00 | 9.0913E+00 | -1.4236E+01 | 7.866E+00 | 0 |
| 7 | 1 | -1.688E-01 | 4.0766E-01 | -1.0391E+00 | 1.5235E+00 | -1.3777E+00 | 0 | 0 |
| 8 | -10.469 | -9.7654E-02 | 1.8878E-01 | 8.6735E-02 | -3.6152E-01 | 2.5437E-01 | -6.4012E-02 | 0 |
| 9 | -3.5893 | -5.0592E-01 | 1.0589E+00 | -1.1024E+00 | 4.7527E-01 | -5.0299E-02 | 0 | 0 |
| 10 | -1.8846 | -3.4496E-01 | 1.211E+00 | -1.7534E+00 | 1.4644E+00 | -7.885E-01 | 2.702E-01 | -4.3415E-02 |
| 11 | -3.5492 | -3.9992E-01 | 6.5466E-01 | -7.8435E-01 | 6.0394E-01 | -2.6604E-01 | 6.0172E-02 | -5.2693E-03 |
| 12 | -5.4824 | -2.1583E-01 | 6.5615E-02 | -1.5258E-02 | 2.3006E-03 | -8.8148E-04 | 1.8622E-04 | 2.9262E-05 |
| 13 | -4.882 | -8.9992E-02 | 3.4387E-02 | -9.4753E-03 | 1.2478E-03 | -2.8093E-05 | -1.1218E-05 | 1.0432E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.27 | mm | 0.0902 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.47 | mm | 0.0678 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.39 | mm | 0.0991 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.38 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
