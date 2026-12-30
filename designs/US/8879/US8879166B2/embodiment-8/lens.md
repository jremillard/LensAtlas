# Miniature camera lens, 6 elements, 3.9 mm, f/2.35

- lens: US8879166B2/embodiment-8
- source: US8879166B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.35
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/2.35, with a
half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.646 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 2 | -194.035 | -0.018 | air | asphere |
| 3 | infinity | 0.115 | air | stop |
| 4 | -3.265 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -24.645 | 0.118 | air | asphere |
| 6 | 2.11 | 0.234 | 1.583 / 30.2 | element 3, asphere |
| 7 | 1.877 | 0.288 | air | asphere |
| 8 | 14.575 | 0.368 | 1.544 / 55.9 | element 4, asphere |
| 9 | -13.599 | 0.318 | air | asphere |
| 10 | -1.944 | 0.411 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.09 | 0.238 | air | asphere |
| 12 | 7.576 | 0.706 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.283 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.3332 | 1.118E-01 | -1.3192E-01 | 3.2994E-01 | -6.9104E-01 | 6.6606E-01 | -2.7813E-01 |
| 2 | -1 | -8.3187E-02 | -3.6581E-03 | 1.7534E-01 | -5.619E-01 | 7.693E-01 | -4.1762E-01 |
| 4 | 2.7158 | 1.1364E-01 | -8.1495E-02 | 1.9353E-01 | -4.475E-01 | 7.1228E-01 | -4.4386E-01 |
| 5 | -30 | 5.467E-02 | -3.2406E-02 | -5.8738E-02 | -1.0753E-02 | 1.5063E-01 | -1.7796E-01 |
| 6 | 2.4545 | -3.2646E-01 | 4.2005E-02 | -2.9326E-01 | 3.4152E-01 | -1.7634E-01 | 0 |
| 7 | 1.8379 | -2.2102E-01 | -3.0011E-02 | 9.5213E-04 | 5.2355E-02 | -3.6132E-02 | 3.2777E-03 |
| 8 | -13.445 | -7.3879E-02 | -1.3353E-02 | 1.8859E-02 | 1.6284E-03 | 1.6956E-03 | 3.1879E-04 |
| 9 | -5.5511 | -2.5795E-02 | -6.1606E-02 | -8.5201E-03 | 6.3402E-03 | 6.2536E-03 | 5.5733E-03 |
| 10 | -4.0971 | 1.4985E-01 | -4.9813E-03 | -1.5785E-01 | 1.3346E-01 | -5.9309E-02 | 1.2086E-02 |
| 11 | -4.0671 | -2.5498E-02 | 1.4583E-01 | -1.0919E-01 | 3.3649E-02 | -4.4796E-03 | 7.247E-05 |
| 12 | -1 | -9.5503E-02 | -1.5234E-02 | 2.6629E-02 | -7.7532E-03 | 7.4988E-04 | 8.0095E-07 |
| 13 | -6.339 | -6.7505E-02 | 2.2305E-02 | -6.7871E-03 | 1.4137E-03 | -1.8027E-04 | 1.0392E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -46.25 | mm | 0.37 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.99 | mm | 0.104 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.03 | mm | 0.0242 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the aspheric term A4 of surface 13 is -6.7505E-02; the patent prints
  -8.7505E-02. Traced with TrueRay, the light spots from the middle to the edge of the field are
  then 0.70, 1.4, 1.7, 4.6 micrometers (rms radius); with the printed value they are 0.81, 10.4,
  8.1, 43.6. No other single wrong digit, sign or power of ten in the table makes them as small, and
  no printed value of the lens depends on this term.
