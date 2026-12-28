# Miniature camera lens, 5 elements, 4.17 mm, f/2.68

- lens: US8786962B2/embodiment-7
- source: US8786962B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.68
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.17 mm at f/2.68, with a half field of
34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.49052 | 0.535 | 1.544 / 55.9 | element 1, asphere |
| 2 | 11.3447 | 0.024 | air | asphere |
| 3 | infinity | 0.138 | air | stop |
| 4 | 5.0383 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.92066 | 0.278 | air | asphere |
| 6 | 10.7185 | 0.302 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.5433 | 0.433 | air | asphere |
| 8 | -0.88736 | 0.31 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.09996 | 0.174 | air | asphere |
| 10 | 2.13748 | 0.834 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.76971 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0891881 | -1.45923E-04 | 1.46177E-02 | -9.90863E-02 | 1.88259E-01 | -1.76757E-01 | 1.58427E-02 | 0 |
| 2 | 14.3813 | -8.95172E-02 | 1.11069E-01 | -1.27617E-01 | -8.31143E-03 | 4.63379E-03 | -9.53415E-03 | 0 |
| 4 | -30.8855 | -2.38189E-01 | 4.70202E-01 | -4.86426E-01 | 1.84201E-01 | -6.53358E-03 | 1.59569E-02 | 0 |
| 5 | -9.11883 | -8.77122E-02 | 3.6348E-01 | -3.50528E-01 | 1.83149E-01 | -3.03684E-03 | -1.27106E-02 | 0 |
| 6 | 6.31914 | -7.28043E-02 | -1.1782E-01 | 2.32441E-01 | -1.37611E-02 | -2.76493E-01 | 3.4561E-01 | -1.5563E-01 |
| 7 | -100 | -1.16543E-02 | -1.21713E-01 | 1.74005E-01 | -3.38514E-02 | 6.0874E-04 | -1.21573E-04 | 0 |
| 8 | -3.12546 | 1.33213E-01 | -4.13368E-01 | 4.56605E-01 | -1.52961E-01 | 1.04554E-02 | -8.71482E-03 | 1.13378E-03 |
| 9 | -0.603471 | 1.78302E-01 | -1.2929E-01 | 4.24363E-02 | 6.03616E-02 | -7.83495E-03 | -2.04677E-02 | 5.30016E-03 |
| 10 | -15.2369 | -1.62722E-01 | 5.33346E-02 | -1.1898E-02 | 1.6176E-03 | 5.32736E-04 | -1.68605E-04 | 3.27236E-06 |
| 11 | -9.16412 | -8.59039E-02 | 2.64668E-02 | -8.12118E-03 | 1.56054E-03 | -1.76515E-04 | 7.63434E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.93 | mm | 0.0394 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.76 | mm | 0.0541 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.6 | mm | 0.133 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -94.1 | mm | 0.753 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
