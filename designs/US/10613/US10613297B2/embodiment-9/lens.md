# Miniature camera lens, 6 elements, 4.33 mm, f/1.95

- lens: US10613297B2/embodiment-9
- source: US10613297B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 1.95
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.33 mm at f/1.95, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.285 | air | stop |
| 2 | 2.196 | 0.613 | 1.545 / 56.1 | element 1, asphere |
| 3 | -32.153 | 0.15 | air | asphere |
| 4 | -25.27 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.92 | 0.384 | air | asphere |
| 6 | 29.025 | 0.55 | 1.614 / 26 | element 3, asphere |
| 7 | 32.847 | 0.208 | air | asphere |
| 8 | -10.511 | 0.85 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.831 | 0.356 | air | asphere |
| 10 | 42.846 | 0.547 | 1.614 / 26 | element 5, asphere |
| 11 | 4.603 | 0.844 | air | asphere |
| 12 | 13.741 | 0.403 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.03 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.060265 | -1.8998E-03 | 7.8787E-03 | -1.7396E-02 | 1.4929E-02 | -4.8744E-03 | -1.5296E-03 | 0 |
| 3 | -90 | -1.3478E-02 | -1.7023E-03 | 9.045E-02 | -1.8557E-01 | 1.4084E-01 | -4.0236E-02 | 9.2204E-08 |
| 4 | -90 | -5.0837E-02 | 9.8624E-02 | -2.7408E-02 | -1.0768E-01 | 1.1649E-01 | -3.6571E-02 | 0 |
| 5 | -89.806 | -1.3082E-02 | 4.5493E-02 | -1.1779E-02 | -7.3151E-02 | 7.3135E-02 | -2.3473E-02 | 0 |
| 6 | 84.369 | -1.2799E-01 | 1.2132E-01 | -3.1826E-01 | 4.5396E-01 | -3.9166E-01 | 1.7518E-01 | -3.2052E-02 |
| 7 | -90 | -1.2221E-01 | 1.5318E-01 | -2.2242E-01 | 1.8258E-01 | -8.7173E-02 | 2.4575E-02 | -3.0894E-03 |
| 8 | 2.6067 | -7.8321E-02 | 1.4633E-01 | -1.5934E-01 | 8.5047E-02 | -2.067E-02 | 1.9179E-03 | 0 |
| 9 | -0.82233 | -5.8543E-03 | 3.4823E-02 | -2.469E-02 | -2.0956E-03 | 8.343E-03 | -3.5527E-03 | 5.3984E-04 |
| 10 | -22.546 | -2.3444E-02 | 2.2181E-02 | -3.5138E-02 | 1.7923E-02 | -4.6441E-03 | 4.865E-04 | 0 |
| 11 | 2.0564 | -1.9068E-02 | -6.4295E-03 | -6.4893E-04 | 1.4871E-03 | -4.8409E-04 | 6.6952E-05 | -3.514E-06 |
| 12 | -5.3252 | -1.1913E-01 | 3.4715E-02 | -9.1856E-03 | 3.2726E-03 | -8.1191E-04 | 1.0113E-04 | -4.9154E-06 |
| 13 | -0.56926 | -1.3989E-01 | 5.0531E-02 | -1.5665E-02 | 3.2686E-03 | -4.2835E-04 | 3.1103E-05 | -9.5524E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 385.37 | mm | 3.08 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
