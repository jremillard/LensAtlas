# Miniature camera lens, 6 elements, 4.454 mm, f/2.2

- lens: US10409034B2/embodiment-2
- source: US10409034B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.454
- f_number: 2.2
- half_field_deg: 41.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.454 mm at f/2.2, with a half field of
41.17 degrees.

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
- Half field: 41.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.717 | 0.592 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 10.406 | 0.049 | air | 2 in the patent, asphere |
| 4 | 6.212 | 0.27 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.883 | 0.472 | air | 4 in the patent, asphere |
| 6 | -322.099 | 0.536 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.958 | 0.23 | air | 6 in the patent, asphere |
| 8 | -3.864 | 0.42 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.204 | 0.317 | air | 8 in the patent, asphere |
| 10 | 3.161 | 0.438 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -58.047 | 0.885 | air | 10 in the patent, asphere |
| 12 | -1.439 | 0.291 | 1.741 / 52.64 | 11 in the patent, element 6, asphere |
| 13 | -5.614 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30216 | 5.942E-03 | 5.4239E-04 | -1.8021E-02 | 3.9574E-03 | -4.0783E-03 | 6.7822E-03 | -1.0204E-02 |
| 3 | 44.115 | -1.2427E-01 | 1.1171E-01 | -3.7376E-02 | -4.1276E-02 | 4.1196E-03 | 7.3738E-03 | -1.4756E-03 |
| 4 | 24.402 | -1.4102E-01 | 1.8544E-01 | -6.4092E-02 | -3.2491E-02 | 4.2226E-03 | 1.2046E-02 | -7.4945E-04 |
| 5 | 4.9699 | -4.3992E-02 | 8.8555E-02 | -4.19E-02 | 1.2582E-02 | -2.2432E-02 | 5.3594E-02 | -3.141E-02 |
| 6 | 0 | -7.1755E-02 | -1.7502E-02 | -1.3573E-02 | -2.0862E-02 | 2.8566E-02 | -1.9795E-02 | 1.5534E-02 |
| 7 | -35.505 | -7.5147E-02 | -2.7445E-02 | 6.9753E-03 | 6.231E-03 | -1.3252E-02 | 7.98E-03 | -7.1281E-04 |
| 8 | -39.093 | -1.1454E-01 | 7.6532E-02 | -1.5047E-02 | -4.4695E-04 | 2.2267E-03 | -1.2932E-03 | 1.7934E-04 |
| 9 | -12.55 | -1.1752E-01 | 5.8477E-02 | -1.0527E-03 | -2.069E-03 | -3.0829E-04 | 1.134E-04 | -1.9682E-06 |
| 10 | -1.3557 | -5.8912E-02 | 1.1645E-03 | -3.0359E-04 | -9.2679E-04 | 5.9259E-04 | -1.9175E-04 | 2.3138E-05 |
| 11 | 0 | 2.8786E-02 | -3.0692E-02 | 8.9507E-03 | -1.6184E-03 | 1.7792E-04 | -1.4057E-05 | 8.7156E-07 |
| 12 | -1.5619 | 2.3497E-02 | -1.5565E-02 | 5.8204E-03 | -9.9131E-04 | 8.9467E-05 | -4.2382E-06 | 8.5864E-08 |
| 13 | -18.651 | 3.8191E-03 | -8.2431E-03 | 2.6983E-03 | -5.1281E-04 | 5.283E-05 | -2.6882E-06 | 6.0303E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.454 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.175 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
