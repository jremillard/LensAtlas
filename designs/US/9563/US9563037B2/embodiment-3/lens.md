# Wide-angle lens, 6 elements, 3.186 mm, f/2.4

- lens: US9563037B2/embodiment-3
- source: US9563037B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.186
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.186 mm at
f/2.4, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01936 | air | stop |
| 2 | 4.1405 | 0.476616 | 1.565 / 58 | element 1, asphere |
| 3 | -37.0774 | 0.368259 | air | asphere |
| 4 | -3.52623 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -12.2793 | 0.05 | air | asphere |
| 6 | 2.83353 | 0.689361 | 1.565 / 58 | element 3, asphere |
| 7 | -11.0224 | 0.127298 | air | asphere |
| 8 | -2.62991 | 0.23 | 1.55 / 56.5 | element 4, asphere |
| 9 | 22.14586 | 0.253844 | air | asphere |
| 10 | 6.07414 | 1.039422 | 1.565 / 54.5 | element 5, asphere |
| 11 | -0.98434 | 0.117452 | air | asphere |
| 12 | 1.54088 | 0.386301 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.57376 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.376227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -50 | 5.12425E-02 | -1.3171E-01 | 1.21347E-01 | -1.17023E-01 | 0 | 0 |
| 3 | -50 | -6.80206E-02 | -6.59791E-02 | 1.4048E-02 | -5.36309E-02 | 0 | 0 |
| 4 | -3.997909 | 6.8079E-02 | -2.15253E-01 | 1.28203E-01 | -9.17108E-02 | 0 | 0 |
| 5 | 50 | 3.10064E-02 | -2.35005E-02 | -1.5163E-02 | 6.39847E-03 | 0 | 0 |
| 6 | -24.798388 | -9.51439E-03 | 5.87503E-03 | -1.62406E-02 | 4.46225E-03 | 0 | 0 |
| 7 | 35.686052 | -2.60881E-02 | -1.21737E-03 | -3.93618E-03 | 1.14287E-03 | 0 | 0 |
| 8 | 0.005386 | 3.08719E-02 | 9.2878E-03 | 2.33988E-03 | -1.6352E-03 | 0 | 0 |
| 9 | -23.84944 | -3.99472E-02 | 4.29032E-03 | 4.67982E-03 | -1.85631E-03 | 0 | 0 |
| 10 | -0.750204 | 1.55747E-03 | 3.52125E-03 | -5.29972E-03 | 4.34951E-04 | 2.83954E-04 | -8.68977E-05 |
| 11 | -3.592243 | 2.66101E-02 | -2.74139E-03 | -2.49497E-03 | -1.84987E-04 | 1.77414E-04 | -1.09338E-05 |
| 12 | -21.007768 | -2.73471E-02 | -3.37401E-03 | -2.08039E-02 | 8.81295E-03 | -1.13895E-03 | 2.07978E-05 |
| 13 | -3.754841 | -2.74178E-02 | -7.71512E-03 | 3.81158E-03 | -6.85832E-04 | 5.81595E-05 | -1.92363E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1861 | mm | 0.0127 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.6198 | mm | 0.053 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.69 | mm | 0.0615 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.0625 | mm | 0.0325 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.5834 | mm | 0.0127 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.7736 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 11,
  12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
