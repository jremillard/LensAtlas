# Miniature camera lens, 6 elements, 4.18 mm, f/2

- lens: US10613297B2/embodiment-2
- source: US10613297B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.18 mm at f/2, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.27 | 0.516 | 1.545 / 56.1 | element 1, asphere |
| 2 | 6.604 | 0.05 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 5.409 | 0.258 | 1.671 / 19.5 | element 2, asphere |
| 5 | 5.53 | 0.352 | air | asphere |
| 6 | 63.633 | 0.5 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.41 | 0.129 | air | asphere |
| 8 | -12.126 | 1.298 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.41 | 0.05 | air | asphere |
| 10 | 7.615 | 0.679 | 1.614 / 26 | element 5, asphere |
| 11 | 2.672 | 1.02 | air | asphere |
| 12 | -45.635 | 0.424 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.812 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.020676 | -2.677E-03 | 1.4152E-02 | -2.2741E-02 | 1.7112E-02 | -8.1587E-03 | -2.0895E-08 | 0 |
| 2 | 16.073 | -7.8133E-02 | 1.3753E-02 | 1.1903E-01 | -2.0192E-01 | 1.235E-01 | -2.7943E-02 | -5.9068E-10 |
| 4 | 22.567 | -1.6972E-01 | 1.2861E-01 | 5.2489E-02 | -1.7997E-01 | 1.2918E-01 | -3.6304E-02 | 0 |
| 5 | -90 | -7.4081E-02 | 5.8558E-02 | 6.7284E-02 | -7.6533E-02 | -5.636E-03 | 1.5544E-02 | 0 |
| 6 | 83.881 | -1.4591E-01 | -8.1054E-02 | 4.247E-01 | -8.5947E-01 | 8.8093E-01 | -4.5463E-01 | 6.7806E-02 |
| 7 | -90 | -4.4837E-02 | -5.7352E-02 | 1.251E-01 | -9.9924E-02 | 4.0286E-02 | -9.0116E-03 | 9.3719E-04 |
| 8 | 2.6067 | 1.0711E-02 | -7.1073E-02 | 1.0041E-01 | -6.1429E-02 | 1.7429E-02 | -1.8128E-03 | 0 |
| 9 | -0.66215 | -3.4523E-02 | 1.2361E-01 | -1.2591E-01 | 5.8791E-02 | -1.1538E-02 | -5.014E-04 | 3.9015E-04 |
| 10 | 6.7773 | -1.6904E-01 | 1.8281E-01 | -1.3172E-01 | 5.1313E-02 | -1.0932E-02 | 9.9122E-04 | 0 |
| 11 | -0.84554 | -1.8231E-01 | 1.2546E-01 | -5.9528E-02 | 1.7237E-02 | -3.0592E-03 | 3.0687E-04 | -1.3013E-05 |
| 12 | -6.4215 | -1.5896E-01 | 4.5899E-02 | -1.0873E-03 | -9.3741E-04 | -3.871E-04 | 1.5026E-04 | -1.2492E-05 |
| 13 | -0.46347 | -1.2421E-01 | 5.009E-02 | -1.5688E-02 | 3.2669E-03 | -4.2747E-04 | 3.1148E-05 | -9.5187E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.09 | mm | 0.0487 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 199.12 | mm | 1.59 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.84 | mm | 0.0867 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
