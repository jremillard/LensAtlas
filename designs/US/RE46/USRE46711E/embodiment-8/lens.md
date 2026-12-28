# Miniature camera lens, 7 elements, 5.08 mm, f/2.2

- lens: USRE46711E/embodiment-8
- source: USRE46711E
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.08 mm at f/2.2, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.10605 | 0.727 | 1.53 / 55.8 | element 1, asphere |
| 2 | 16.3773 | 0.058 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | 9.3964 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.1712 | 0.447 | air | asphere |
| 6 | -6.9047 | 0.449 | 1.53 / 55.8 | element 3, asphere |
| 7 | -3.7456 | 0.05 | air | asphere |
| 8 | -237.5317 | 0.364 | 1.53 / 55.8 | element 4, asphere |
| 9 | -91.2717 | 0.476 | air | asphere |
| 10 | -1.26493 | 0.3 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.6877 | 0.09 | air | asphere |
| 12 | 4.7165 | 0.612 | 1.53 / 55.8 | element 6, asphere |
| 13 | -4.604 | 0.936 | air | asphere |
| 14 | -4.0914 | 0.46 | 1.53 / 55.8 | element 7, asphere |
| 15 | 3.7208 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.890178 | -4.95272E-03 | -1.44552E-02 | 2.49942E-02 | -2.93336E-02 | 1.61703E-02 | -4.07081E-03 |
| 2 | -0.361096 | -4.57358E-02 | 5.2977E-02 | -3.15473E-02 | 2.41746E-03 | 4.3975E-03 | -1.46693E-03 |
| 4 | -38.3218 | -9.83371E-02 | 1.11966E-01 | -6.3164E-02 | 7.64209E-03 | 1.24249E-02 | -4.15965E-03 |
| 5 | -9.14738 | -5.31829E-02 | 6.97942E-02 | -3.75623E-02 | 1.03095E-02 | 5.48284E-04 | 1.09866E-03 |
| 6 | -19.8164 | -3.94999E-02 | -1.95451E-02 | 3.72584E-04 | -8.46446E-03 | 2.58665E-03 | -1.17926E-08 |
| 7 | -2.56555 | -6.18956E-02 | 1.87497E-02 | -1.53337E-02 | 2.17052E-03 | 1.95878E-03 | -4.05129E-04 |
| 8 | 3 | -1.04186E-01 | 4.15342E-03 | 8.38758E-03 | 8.77193E-04 | -4.85466E-04 | 1.22623E-05 |
| 9 | -1.03183 | -5.10015E-02 | -2.98507E-02 | 9.54388E-03 | 1.30623E-03 | -4.86555E-04 | 8.10409E-06 |
| 10 | -1.76852 | 1.5555E-01 | -1.66325E-01 | 9.12039E-02 | -4.24285E-02 | 1.37199E-02 | -1.81567E-03 |
| 11 | -3.42595 | 3.32805E-02 | -5.00058E-02 | 2.7015E-02 | -1.14852E-02 | 2.89303E-03 | -2.38389E-04 |
| 12 | -6.58821 | -6.25392E-02 | 2.57139E-02 | -7.55747E-03 | 9.90623E-04 | -1.45805E-04 | 1.3085E-05 |
| 13 | -16.1451 | -8.1441E-03 | -7.65552E-03 | 9.57982E-03 | -3.64717E-03 | 5.80279E-04 | -3.36611E-05 |
| 14 | -2.62115 | -4.42315E-02 | 7.71517E-03 | -2.57484E-04 | -1.43974E-05 | 7.50606E-07 | -2.4654E-08 |
| 15 | -21.1643 | -2.19259E-02 | 3.60828E-03 | -5.48595E-04 | 5.09581E-05 | -3.19315E-06 | 1.00041E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.76 | mm | 0.0941 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.72 | mm | 0.118 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 279.46 | mm | 2.24 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.7 | mm | 0.0856 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
