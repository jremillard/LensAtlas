# Miniature camera lens, 5 elements, 8.55 mm, f/1.65

- lens: US9341820B2/embodiment-3
- source: US9341820B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.55
- f_number: 1.65
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 8.55 mm at f/1.65, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.552 | air | stop |
| 2 | 5.069 | 3 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.246 | 0.4 | air | asphere |
| 4 | -2.152 | 0.5 | 1.607 / 26.6 | element 2, asphere |
| 5 | 4.091 | 0.2 | air | asphere |
| 6 | 4.631 | 0.613 | 1.65 / 21.4 | element 3, asphere |
| 7 | 83.211 | 0.156 | air | asphere |
| 8 | 1.971 | 1.513 | 1.544 / 55.9 | element 4, asphere |
| 9 | 118.721 | 0.347 | air | asphere |
| 10 | -4.6 | 0.814 | 1.544 / 55.9 | element 5, asphere |
| 11 | 31.924 | 0.703 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3585 | 1.4218E-04 | -1.6306E-04 | -1.8191E-05 | 2.0653E-06 | -4.3682E-07 | 8.8272E-09 | 0 |
| 3 | -27.767 | -7.2498E-04 | -2.2655E-03 | 3.1377E-04 | -2.0134E-06 | -2.6454E-06 | 1.519E-07 | 0 |
| 4 | -4.8579 | 1.3121E-02 | -7.1197E-03 | 2.3747E-03 | -5.147E-04 | 7.2456E-05 | -5.8702E-06 | 2.0401E-07 |
| 5 | -33.016 | -2.6116E-02 | 5.6094E-03 | -4.9389E-04 | -2.5719E-05 | 1.2238E-06 | 7.8554E-07 | -5.0865E-08 |
| 6 | -0.77355 | -5.2539E-02 | 9.8318E-03 | -1.0851E-03 | 1.1517E-05 | 5.3802E-06 | 4.4894E-07 | -6.0659E-08 |
| 7 | -50 | -2.1894E-02 | 7.665E-03 | -2.7259E-03 | 6.7769E-04 | -1.021E-04 | 8.7551E-06 | -3.1472E-07 |
| 8 | -4.689 | 7.2604E-03 | 2.8813E-03 | -2.6818E-03 | 9.3204E-04 | -1.9913E-04 | 2.2273E-05 | -9.6382E-07 |
| 9 | -20 | 5.6113E-03 | 4.4644E-03 | -2.635E-03 | 1.2824E-03 | -3.7993E-04 | 5.3812E-05 | -2.8329E-06 |
| 10 | -9.118 | 9.2445E-03 | 5.9422E-03 | -3.9193E-03 | 1.6956E-03 | -4.1985E-04 | 5.2563E-05 | -2.5861E-06 |
| 11 | -20 | 2.0017E-02 | -1.3504E-03 | -3.5177E-04 | 6.5017E-05 | 5.1341E-06 | -2.1823E-06 | 1.417E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.55 | mm | 0.0342 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.28 | mm | 0.0422 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.52 | mm | 0.0602 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
