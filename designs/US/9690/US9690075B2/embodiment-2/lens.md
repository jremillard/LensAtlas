# Miniature camera lens, 6 elements, 4.566 mm

- lens: US9690075B2/embodiment-2
- source: US9690075B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.566
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.566 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27884 | air | stop |
| 2 | 2.69808 | 0.615667 | 1.565 / 58 | element 1, asphere |
| 3 | 36.82125 | 0.375222 | air | asphere |
| 4 | -5.59997 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | -149.788 | 0.367925 | air | asphere |
| 6 | 5.75247 | 0.463542 | 1.65 / 21.4 | element 3, asphere |
| 7 | 6.38774 | 0.139014 | air | asphere |
| 8 | -23.33 | 0.976288 | 1.565 / 58 | element 4, asphere |
| 9 | -11.5262 | 0.313688 | air | asphere |
| 10 | 49.71648 | 1.252173 | 1.565 / 58 | element 5, asphere |
| 11 | -1.68851 | 0.624505 | air | asphere |
| 12 | -9.82283 | 0.422413 | 1.583 / 33.02 | element 6, asphere |
| 13 | 1.80826 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.391053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.268 | 1.31658E-03 | 1.6543E-03 | -4.40661E-04 | 2.8524E-04 | 0 | 0 |
| 3 | -18.484172 | 5.50213E-03 | 1.03065E-03 | -7.0048E-04 | 2.56566E-04 | 0 | 0 |
| 4 | -20.896604 | 2.8265E-02 | -7.99521E-03 | -5.26294E-04 | 7.33741E-04 | 0 | 0 |
| 5 | -50 | 2.22572E-02 | -7.8439E-03 | -2.15082E-04 | 1.11202E-04 | 0 | 0 |
| 6 | -0.253417 | -5.67541E-02 | -5.03286E-03 | -2.681E-03 | -1.30029E-03 | 0 | 0 |
| 7 | -6.878887 | -1.78272E-02 | -5.14051E-03 | -3.91816E-05 | 3.01471E-04 | 0 | 0 |
| 8 | 50 | 1.39769E-03 | -1.20506E-03 | 3.29943E-04 | 5.15154E-05 | 3.64651E-04 | -3.97875E-05 |
| 9 | 21.693663 | -2.69463E-02 | -4.86246E-03 | -1.36871E-04 | 3.36947E-04 | 0 | 0 |
| 10 | 17.782875 | -3.45446E-02 | 4.25712E-03 | -4.34139E-03 | -1.39398E-04 | 1.52979E-06 | 2.07886E-06 |
| 11 | -2.821013 | -6.8669E-03 | -3.11991E-03 | -9.80492E-05 | -2.16094E-05 | 0 | 0 |
| 12 | 3.538467 | -3.5886E-02 | 4.63036E-03 | -5.35599E-05 | -5.72993E-05 | 3.89295E-06 | -1.72263E-07 |
| 13 | -5.692642 | -2.55765E-02 | 4.67055E-03 | -4.78629E-04 | 1.24673E-05 | 7.33719E-07 | -3.84374E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56647 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.10346 | mm | 0.0408 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.52527 | mm | 0.0762 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 68.4675 | mm | 0.548 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.0266 | mm | 0.312 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.90688 | mm | 0.0233 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.57068 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated 69.1194). The patent means something else, or the number was misread.
