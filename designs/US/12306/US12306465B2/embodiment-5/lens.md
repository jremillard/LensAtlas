# Miniature camera lens, 5 elements, 6.26 mm, f/1.3

- lens: US12306465B2/embodiment-5
- source: US12306465B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.3
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.26 mm at
f/1.3, with a half field of 26.4 degrees.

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
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 12.9112 | 2.175 | 1.544 / 56 | element 1, asphere |
| 3 | -11.2002 | 0.656 | air | asphere |
| 4 | -3.2096 | 1.817 | 1.686 / 18.4 | element 2, asphere |
| 5 | -5.1504 | 0.127 | air | asphere |
| 6 | 4.9609 | 2.9 | 1.744 / 44.8 | element 3, asphere |
| 7 | -6.562 | 0.286 | air | asphere |
| 8 | -3.717 | 1.022 | 1.66 / 20.4 | element 4, asphere |
| 9 | -5.0373 | 0.67 | air | asphere |
| 10 | -2.5198 | 0.516 | 1.669 / 19.5 | element 5, asphere |
| 11 | -5.2843 | 1.663 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 13.1234 | -4.00108E-03 | -4.68775E-04 | 3.49105E-05 | -4.59017E-06 | -2.87173E-07 | 0 | 0 |
| 3 | 7.26595 | -2.03836E-03 | -1.06095E-03 | 7.87169E-05 | -1.93471E-06 | 1.29734E-08 | 0 | 0 |
| 4 | -3.0831 | 2.11704E-03 | -1.62125E-03 | 1.38163E-04 | -2.97094E-06 | 1.36668E-08 | 0 | 0 |
| 5 | -1.79628 | 3.00515E-04 | -2.81056E-04 | 2.36821E-05 | -8.17131E-07 | 6.41053E-09 | 0 | 0 |
| 6 | 0.139896 | -4.7281E-03 | 1.75765E-04 | -9.49749E-06 | 2.10151E-07 | 1.82409E-10 | 0 | 0 |
| 7 | -4.62433 | -9.43991E-04 | 9.30241E-05 | -8.70601E-06 | 4.92755E-07 | -5.77288E-10 | 0 | 0 |
| 8 | -0.91872 | 5.45639E-03 | -1.13618E-04 | -6.30125E-07 | 6.04374E-07 | -1.65731E-08 | -2.55772E-10 | 0 |
| 9 | 0.996869 | 2.80957E-03 | 6.5488E-04 | -1.23152E-05 | -2.83712E-06 | 3.49715E-07 | -5.11216E-11 | 0 |
| 10 | -6.84014 | 5.32989E-03 | -2.16758E-04 | -1.19281E-05 | 1.08356E-06 | 8.59463E-08 | -3.44143E-10 | -1.69568E-10 |
| 11 | -50 | 2.06724E-02 | -2.30735E-03 | 1.07369E-04 | 8.83897E-06 | -1.89531E-06 | 9.66649E-08 | -8.5045E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.39 | mm | 0.0911 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.06 | mm | 0.16 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.25 | mm | 0.034 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.04 | mm | 0.248 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
