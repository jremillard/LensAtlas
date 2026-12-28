# Miniature camera lens, 5 elements, 8.88 mm, f/2

- lens: US9341820B2/embodiment-2
- source: US9341820B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.88
- f_number: 2
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 8.88 mm at f/2, with a half field of 14 degrees.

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
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -30, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.53 | air | stop |
| 2 | 4.549 | 2.583 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.559 | 0.504 | air | asphere |
| 4 | -2.484 | 0.5 | 1.639 / 23.5 | element 2, asphere |
| 5 | 7.685 | 0.2 | air | asphere |
| 6 | 4.107 | 0.674 | 1.639 / 23.5 | element 3, asphere |
| 7 | -39.659 | 0.185 | air | asphere |
| 8 | 2.303 | 0.708 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.208 | 0.391 | air | asphere |
| 10 | -20.975 | 0.913 | 1.544 / 55.9 | element 5, asphere |
| 11 | 28.436 | 1.549 | air | asphere |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 2.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1584 | 6.3572E-04 | -4.4595E-05 | -3.2254E-05 | 7.5913E-06 | -1.0427E-06 | 4.6052E-08 | 0 |
| 3 | -43.57 | 4.8378E-03 | -3.123E-03 | 6.8669E-04 | -2.1563E-05 | -1.7377E-05 | 2.0265E-06 | 0 |
| 4 | -8.9586 | 1.6859E-02 | -9.2693E-03 | 4.2304E-03 | -1.2293E-03 | 2.1927E-04 | -2.3958E-05 | 1.2843E-06 |
| 5 | 2.5013 | -2.109E-02 | 5.8186E-03 | -4.9787E-04 | -4.2278E-05 | -1.4353E-05 | 1.5481E-07 | 5.0453E-07 |
| 6 | 1.1842 | -6.9882E-02 | 1.6939E-02 | -2.0971E-03 | 2.2031E-05 | 8.0748E-06 | -1.5049E-06 | 4.0675E-07 |
| 7 | -50 | -2.7275E-02 | 1.4484E-02 | -5.139E-03 | 1.4877E-03 | -2.9738E-04 | 3.5128E-05 | -1.5322E-06 |
| 8 | -6.1392 | 6.5688E-03 | 9.8039E-03 | -6.7248E-03 | 2.2586E-03 | -5.3074E-04 | 7.6999E-05 | -4.615E-06 |
| 9 | -15.701 | -1.1786E-03 | 1.4359E-02 | -6.6193E-03 | 3.0376E-03 | -1.0896E-03 | 1.9747E-04 | -1.3375E-05 |
| 10 | -15.378 | 9.1669E-03 | 1.8322E-02 | -9.0951E-03 | 3.8962E-03 | -1.1432E-03 | 1.7691E-04 | -1.0977E-05 |
| 11 | 3 | 2.0443E-02 | 4.4605E-03 | -2.2675E-03 | 5.8146E-04 | -4.3937E-05 | -3.8702E-06 | 7.2252E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.88 | mm | 0.0355 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.05 | mm | 0.0484 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.88 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.27 | mm | 0.0662 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.04 | mm | 0.176 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  curved image surface.
