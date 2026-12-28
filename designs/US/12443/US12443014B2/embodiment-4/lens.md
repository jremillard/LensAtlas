# Telephoto lens, 5 elements, 18.73 mm, f/2.65

- lens: US12443014B2/embodiment-4
- source: US12443014B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.73
- f_number: 2.65
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 18.73 mm at f/2.65, with a half field of 11.5 degrees.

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
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6831 | 1.05 | 1.544 / 56 | element 1, asphere |
| 2 | 3.9804 | 1.136 | air | asphere |
| 3 | infinity | -0.79 | air | stop |
| 4 | 12.6566 | 1.078 | 1.544 / 56 | element 2, asphere |
| 5 | -7.2697 | 0.246 | air | asphere |
| 6 | -8.2351 | 0.85 | 1.639 / 23.5 | element 3, asphere |
| 7 | 10.6343 | 0.06 | air | asphere |
| 8 | 2.3147 | 0.45 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.189 | 0.214 | air | asphere |
| 10 | 3.3434 | 0.426 | 1.68 / 18.2 | element 5, asphere |
| 11 | 4.0003 | 1.702 | air | asphere |
| 12 | infinity | 0.73 | air |  |
| 13 | infinity | 13 | 1.517 / 64.2 |  |
| 14 | infinity | 1.286 | air |  |
| 15 | infinity | 0.333 | 1.516 / 64.1 |  |
| 16 | infinity | 0.052 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.170779 | -1.87668E-03 | -3.9998E-05 | -3.69751E-06 | -2.3346E-07 | -2.94377E-08 | 0 | 0 |
| 2 | -3.19734 | 3.35215E-04 | -1.0414E-04 | -5.30168E-06 | -4.55364E-08 | 5.57749E-09 | 1.1881E-10 | 8.57384E-11 |
| 4 | -1.36499 | 1.07638E-03 | 2.29053E-04 | 4.84755E-06 | -3.42816E-07 | -2.77691E-08 | 3.40887E-09 | -2.94802E-10 |
| 5 | -1 | 9.03259E-03 | 5.91699E-05 | 2.72902E-06 | -6.36057E-07 | -1.28037E-07 | 3.51865E-09 | 0 |
| 6 | -1 | 8.66988E-03 | -6.59027E-05 | -2.89311E-05 | -6.44945E-07 | 1.36614E-07 | 1.83741E-08 | -1.32116E-09 |
| 7 | -30.5189 | 4.86325E-03 | -1.16156E-04 | 4.09819E-05 | -6.08145E-06 | -7.16952E-08 | 1.64973E-07 | -1.18714E-08 |
| 8 | -1.65296 | -3.44471E-03 | -1.83282E-05 | -4.04084E-05 | -9.44538E-06 | 1.00223E-07 | 1.64093E-07 | -1.18919E-08 |
| 9 | -1.69337 | -5.63871E-03 | 3.31559E-04 | -2.90345E-05 | 1.41182E-06 | -2.33841E-07 | -1.87407E-07 | 1.91962E-08 |
| 10 | 0.206245 | -1.29021E-03 | -9.08271E-04 | -1.43779E-05 | 5.92268E-06 | -1.4595E-07 | 1.1002E-07 | -2.53349E-08 |
| 11 | 0.895779 | 5.15989E-03 | -1.41253E-03 | -1.10817E-04 | 3.12219E-06 | 2.6197E-06 | 1.00846E-07 | -4.69579E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.73 | mm | 0.0749 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 40.38 | mm | 0.323 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.65 | mm | 0.0692 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.14 | mm | 0.0571 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 159.72 | mm | 1.28 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.71 | mm | 0.19 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
