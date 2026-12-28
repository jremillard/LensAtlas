# Miniature camera lens, 7 elements, 8.259 mm, f/1.4

- lens: US10295785B2/embodiment-6
- source: US10295785B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.259
- f_number: 1.4
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 8.259 mm at
f/1.4, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6099 | air | stop |
| 2 | 8.91317 | 0.782196 | 1.565 / 58 | element 1, asphere |
| 3 | 174.9729 | 0.05 | air | asphere |
| 4 | 3.99673 | 0.302029 | 1.565 / 58 | element 2, asphere |
| 5 | 3.73617 | 1.280292 | air | asphere |
| 6 | 13.30699 | 0.344212 | 1.661 / 20.4 | element 3, asphere |
| 7 | 7.0013 | 0.213144 | air | asphere |
| 8 | 15.96323 | 3.580727 | 1.565 / 58 | element 4, asphere |
| 9 | -3.02418 | 0.126363 | air | asphere |
| 10 | -1.67484 | 0.392668 | 1.583 / 30.2 | element 5, asphere |
| 11 | -9.47976 | 0.190583 | air | asphere |
| 12 | 2.33605 | 1.413813 | 1.607 / 26.6 | element 6, asphere |
| 13 | 11.80476 | 2.68774 | air | asphere |
| 14 | -7.75524 | 1.007321 | 1.661 / 20.4 | element 7, asphere |
| 15 | 13.31519 | 0.6 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.124713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.68132E-03 | -1.18952E-04 | 1.13362E-05 | -1.2437E-07 |
| 3 | 0 | 7.29332E-04 | 1.51141E-06 | -8.90408E-08 | 6.38531E-08 |
| 4 | 0 | -1.03845E-02 | 1.46163E-04 | 2.86279E-06 | -1.51391E-06 |
| 5 | 0 | -1.08021E-02 | -7.31736E-05 | 1.80317E-05 | -3.09578E-06 |
| 6 | 0 | -6.35038E-03 | -2.275E-04 | -1.22835E-06 | -9.05325E-07 |
| 7 | 0 | -5.5812E-03 | 4.3552E-05 | -1.39864E-06 | -6.79016E-08 |
| 8 | 5.074513 | -1.63416E-03 | 8.56437E-05 | -1.01809E-05 | -7.33584E-08 |
| 9 | -4.180968 | -1.38324E-03 | -1.18127E-04 | 1.03416E-05 | -3.34786E-07 |
| 10 | -5.859986 | 9.37551E-04 | 4.52929E-05 | -1.94722E-06 | 4.45261E-08 |
| 11 | -1.927565 | -7.27402E-04 | 2.15537E-05 | -1.10265E-06 | 6.33913E-08 |
| 12 | -10.569375 | 3.40542E-03 | -2.76232E-04 | 8.45204E-06 | -2.71285E-07 |
| 13 | -0.696079 | 1.0899E-03 | -6.06066E-05 | -4.44237E-06 | 1.08531E-07 |
| 14 | -0.107181 | -3.23765E-03 | 5.46806E-05 | 3.28949E-06 | -8.0725E-08 |
| 15 | -3.616654 | -2.16274E-03 | 3.14064E-05 | -7.54622E-08 | -2.63984E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.259 | mm | 0.033 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.5419 | mm | 0.132 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -174.123 | mm | 1.39 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.6527 | mm | 0.181 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.81431 | mm | 0.0385 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.53427 | mm | 0.0283 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.51029 | mm | 0.0361 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.21183 | mm | 0.0577 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful values** `f_element3` (calculated -22.8488), `f_element7` (calculated -7.27584): patent
  computes focal lengths at 555 nm; the table's indices are d-line (about 1% for high-dispersion
  elements).
