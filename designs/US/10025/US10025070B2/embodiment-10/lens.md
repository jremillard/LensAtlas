# Miniature camera lens, 6 elements, 4.24 mm, f/2.18

- lens: US10025070B2/embodiment-10
- source: US10025070B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.18
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.24 mm at
f/2.18, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.567 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.076 | 0.042 | air | asphere |
| 4 | 4.542 | 0.226 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.719 | 0.503 | air | asphere |
| 6 | -93 | 0.24 | 1.614 / 25.6 | element 3, asphere |
| 7 | -155 | 0.311 | air | asphere |
| 8 | -1.41 | 0.62 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.963 | 0.086 | air | asphere |
| 10 | -6.312 | 0.32 | 1.634 / 23.8 | element 5, asphere |
| 11 | 177 | 0.051 | air | asphere |
| 12 | 2.384 | 0.589 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.287 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0074 | -4.8528E-02 | 4.1283E-02 | -2.104E-01 | 2.5945E-01 | -1.6567E-01 | -5.9039E-03 | 0 |
| 3 | -12.472 | -1.4008E-01 | 2.3698E-02 | 2.1155E-01 | -4.5253E-01 | 3.2434E-01 | -8.6034E-02 | 0 |
| 4 | -20 | -1.5715E-01 | 1.7977E-01 | 2.0588E-01 | -6.558E-01 | 6.5102E-01 | -2.1035E-01 | 0 |
| 5 | -13.521 | -2.4684E-02 | 1.164E-01 | 2.0905E-01 | -6.7862E-01 | 7.6088E-01 | -2.5157E-01 | 0 |
| 6 | -7.6774 | -1.524E-01 | -3.1034E-01 | 8.668E-01 | -1.9898E+00 | 2.0484E+00 | -7.0658E-01 | 1.5015E-02 |
| 7 | -20 | -9.4759E-02 | -2.12E-01 | 5.806E-01 | -1.0286E+00 | 9.3308E-01 | -3.492E-01 | 3.9843E-02 |
| 8 | -4.93 | -1.5188E-01 | 2.0738E-01 | -7.9702E-02 | 1.8006E-02 | -7.314E-03 | 3.0253E-04 | 0 |
| 9 | -1.3143 | -3.3776E-02 | 1.9571E-01 | -3.8162E-01 | 4.4027E-01 | -2.5216E-01 | 6.8179E-02 | -7.0829E-03 |
| 10 | -1.1064 | 9.0424E-03 | -5.6054E-02 | 1.996E-02 | -2.8929E-03 | 9.0069E-05 | -1.5435E-08 | 0 |
| 11 | -15.351 | -5.2301E-02 | -3.9899E-02 | 2.7397E-02 | -8.6901E-03 | 2.4376E-03 | -4.5901E-04 | 3.3211E-05 |
| 12 | -66.095 | -7.2967E-02 | -3.106E-02 | 3.0432E-02 | -8.4011E-03 | 1.04E-03 | -5.2316E-05 | 3.4821E-07 |
| 13 | -10.483 | -5.9824E-02 | 1.4031E-02 | -1.6866E-03 | -3.0301E-04 | 1.3317E-04 | -1.7384E-05 | 8.0751E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.58 | mm | 0.253 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -379.1 | mm | 3.03 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.61 | mm | 0.0769 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
