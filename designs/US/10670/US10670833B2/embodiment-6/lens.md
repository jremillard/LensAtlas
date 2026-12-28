# Wide-angle lens, 6 elements, 2.75 mm, f/1.87

- lens: US10670833B2/embodiment-6
- source: US10670833B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 1.87
- half_field_deg: 62.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
2.75 mm at f/1.87, with a half field of 62.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.194 | 3.192 | 1.729 / 54.7 | element 1 |
| 2 | 2.961 | 2.473 | air |  |
| 3 | -94.426 | 4.444 | 1.834 / 37.3 | element 2 |
| 4 | -5.638 | 0.409 | air |  |
| 5 | infinity | 0.472 | air | stop |
| 6 | 8.676 | 0.55 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.771 | 0.321 | air | asphere |
| 8 | -28.996 | 1.068 | 1.511 / 56.8 | element 4, asphere |
| 9 | 17.139 | 0.371 | air | asphere |
| 10 | 2.281 | 2.432 | 1.544 / 56 | element 5, asphere |
| 11 | -2.049 | 0.336 | air | asphere |
| 12 | -1.046 | 0.748 | 1.66 / 20.4 | element 6, asphere |
| 13 | -1.927 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 2.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -53.578 | -2.7514E-02 | -1.1174E-03 | -5.368E-05 | -1.7901E-04 | 0 | 0 | 0 |
| 7 | 0.87986 | -3.5651E-02 | 4.3575E-03 | -3.1586E-03 | 1.2947E-03 | -2.3496E-04 | 1.5078E-05 | 0 |
| 8 | -55.653 | 5.191E-03 | -6.2241E-04 | -1.3556E-03 | 8.5966E-04 | -1.6585E-04 | 1.0814E-05 | 0 |
| 9 | 24.716 | -9.2004E-02 | 3.8694E-02 | -1.4055E-02 | 3.3069E-03 | -4.2181E-04 | 2.2388E-05 | 0 |
| 10 | -7.2996 | -8.4347E-03 | -3.1726E-04 | 2.6315E-04 | -1.1955E-04 | 2.3468E-05 | -1.9297E-06 | 0 |
| 11 | -0.68914 | 6.369E-02 | -2.5674E-02 | 7.408E-03 | -1.5267E-03 | 2.081E-04 | -1.6326E-05 | 5.7048E-07 |
| 12 | -2.402 | 4.2054E-02 | -2.5213E-02 | 8.5131E-03 | -1.8585E-03 | 2.3941E-04 | -1.5736E-05 | 4.079E-07 |
| 13 | -2.4975 | 4.9912E-02 | -1.8346E-02 | 4.667E-03 | -8.0105E-04 | 8.3983E-05 | -4.6978E-06 | 1.0698E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.01 | mm | 0.136 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.92 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
