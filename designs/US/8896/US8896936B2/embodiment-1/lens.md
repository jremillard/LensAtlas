# Miniature camera lens, 5 elements, 3.48 mm, f/2.6

- lens: US8896936B2/embodiment-1
- source: US8896936B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.48 mm at f/2.6, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.484 | 0.325 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.881 | 0.045 | air | asphere |
| 4 | 1.128 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.78 | 0.202 | air | asphere |
| 6 | 3.715 | 0.451 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.021 | 0.469 | air | asphere |
| 8 | -0.543 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.755 | 0.045 | air | asphere |
| 10 | -44.843 | 1.2 | 1.544 / 55.9 | element 5, asphere |
| 11 | -26.47 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3895 | 7.3378E-02 | -5.201E-02 | 1.0676E-01 | 3.2431E-01 | -1.6823E-01 | -1.7516E-01 | 0 |
| 3 | 3 | -8.3233E-02 | 7.0677E-01 | -5.3573E-01 | 1.3366E-01 | 9.7502E-02 | 2.9087E-01 | 0 |
| 4 | -6.1252 | -1.2071E-01 | 3.5715E-01 | -2.7964E-01 | -5.3097E-02 | -1.0128E-01 | -2.1514E-02 | 0 |
| 5 | -2.2723 | -1.4828E-01 | 4.5946E-01 | -5.0737E-01 | 8.1618E-02 | -1.0363E-01 | -8.5942E-02 | 0 |
| 6 | 2.3914 | 5.0249E-02 | 2.0732E-01 | 2.8825E-01 | -2.3264E-01 | -4.2622E-01 | 4.3739E-01 | -6.3428E-02 |
| 7 | -5.8637 | -4.5442E-02 | 2.3239E-01 | 2.447E-01 | 4.6846E-04 | 3.1227E-01 | -3.2321E-02 | 0 |
| 8 | -1.3148 | 2.5889E-01 | 1.0676E-01 | 2.5501E-01 | -3.3582E-01 | -2.0706E-02 | -3.6097E-02 | 4.6733E-03 |
| 9 | -0.87876 | 2.2108E-01 | 3.4022E-02 | 1.5013E-01 | 4.7181E-02 | -8.8196E-02 | -7.1102E-02 | 3.8662E-02 |
| 10 | -1 | -2.2825E-01 | 2.9676E-02 | -2.3898E-03 | 2.0121E-02 | 1.5141E-02 | 2.6847E-03 | -8.2005E-03 |
| 11 | -1 | -8.113E-02 | 9.6233E-03 | -5.2822E-03 | 2.3021E-03 | -4.8306E-04 | 1.1943E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.76 | mm | 0.0541 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 116.05 | mm | 0.928 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
