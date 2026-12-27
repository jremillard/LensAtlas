# Miniature camera lens, 6 elements, 4.571 mm

- lens: US9599793B2/embodiment-2
- source: US9599793B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.571
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.571 mm.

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
| 1 | infinity | -0.02803 | air | stop |
| 2 | 3.34951 | 0.585938 | 1.565 / 54.5 | element 1, asphere |
| 3 | -14.1945 | 0.111812 | air | asphere |
| 4 | 3.51374 | 0.23 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.27398 | 0.792151 | air | asphere |
| 6 | -2.93775 | 0.23 | 1.632 / 23.4 | element 3, asphere |
| 7 | -5.48529 | 0.05 | air | asphere |
| 8 | 8.95133 | 0.597982 | 1.565 / 58 | element 4, asphere |
| 9 | -10.241 | 0.122133 | air | asphere |
| 10 | -7.55505 | 2.524137 | 1.565 / 58 | element 5, asphere |
| 11 | -1.3639 | 0.05 | air | asphere |
| 12 | 3.71279 | 0.825093 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.02277 | 1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.369788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.08186902 | 4.03935E-03 | 6.76937E-04 | -7.54033E-04 | 3.71875E-04 | 0 | 0 |
| 3 | 50 | 3.15999E-02 | -1.04561E-02 | 2.5268E-03 | 6.6389E-05 | 0 | 0 |
| 4 | -22.37089363 | -1.40185E-03 | -5.79762E-03 | 4.7423E-04 | 5.74018E-04 | 0 | 0 |
| 5 | -9.38738013 | -1.16074E-02 | -4.92875E-03 | -1.0703E-03 | 3.61864E-04 | 0 | 0 |
| 6 | -6.242281257 | -3.09055E-03 | -6.39943E-03 | -3.61838E-03 | 8.29439E-05 | 0 | 0 |
| 7 | 4.540182583 | 3.46193E-02 | -4.88757E-04 | -1.15972E-04 | -7.67556E-05 | 0 | 0 |
| 8 | -50 | -2.42835E-02 | 5.0122E-03 | -4.24391E-04 | 9.95514E-06 | 0 | 0 |
| 9 | 21.45469713 | -3.21497E-02 | 1.28885E-03 | 6.04565E-04 | 1.60257E-04 | -8.26664E-05 | 6.5023E-06 |
| 10 | 7.838326605 | -8.40916E-03 | -5.7E-04 | 9.7562E-04 | 2.05047E-04 | 4.06319E-06 | -3.12287E-08 |
| 11 | -3.404911386 | -1.61701E-02 | 8.68185E-04 | 2.7602E-05 | -3.5582E-05 | -1.11387E-06 | 9.75535E-10 |
| 12 | -32.43001728 | -5.5055E-03 | -3.2186E-03 | 4.27467E-04 | -4.48304E-06 | 2.13403E-07 | -3.32753E-09 |
| 13 | 4.074412445 | -8.14091E-03 | 1.10733E-04 | 3.59753E-05 | -5.22401E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5713 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.855 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.987 | mm | 0.0879 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.3712 | mm | 0.083 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.55 | mm | 0.0684 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.5678 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.7297 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
