# Miniature camera lens, 6 elements, 4.713 mm, f/1.7

- lens: US10054767B2/embodiment-6
- source: US10054767B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.713
- f_number: 1.7
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.713 mm at
f/1.7, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.909739014 | 0.694 | 1.544 / 55.96 | element 1, asphere |
| 3 | 75.86990514 | 0 | air | asphere |
| 4 | infinity | 0.075 | air |  |
| 5 | 6.131804368 | 0.325 | 1.584 / 29.88 | element 2, asphere |
| 6 | 3.368669815 | 0.373 | air | asphere |
| 7 | 3.626294858 | 0.325 | 1.642 / 22.46 | element 3, asphere |
| 8 | 2.238777773 | 0.134 | air | asphere |
| 9 | 2.873247165 | 0.85 | 1.544 / 55.96 | element 4, asphere |
| 10 | -9.699818102 | 0.493 | air | asphere |
| 11 | -1.711275285 | 0.977 | 1.544 / 55.96 | element 5, asphere |
| 12 | -1.291070246 | 0.05 | air | asphere |
| 13 | 2.789177322 | 0.925 | 1.642 / 22.46 | element 6, asphere |
| 14 | 1.400897429 | 0.729 | air | asphere |
| 15 | infinity | 0.269 | 1.517 / 64.13 |  |
| 16 | infinity | 1.081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -77.69994 | 1.337743E-01 | -2.19268E-01 | 2.51729E-01 | -1.98639E-01 | 9.693028E-02 | -2.635284E-02 | 3.016905E-03 |
| 3 | -22.94206 | 3.723703E-02 | -1.965532E-01 | 2.363838E-01 | -1.573076E-01 | 6.135687E-02 | -1.345582E-02 | 1.283905E-03 |
| 5 | -90 | 1.392474E-01 | -3.333182E-01 | 3.436517E-01 | -1.929823E-01 | 6.096643E-02 | -1.013267E-02 | 6.661149E-04 |
| 6 | -52.5399 | 2.082464E-01 | -3.320451E-01 | 3.06115E-01 | -1.733317E-01 | 5.918826E-02 | -1.14577E-02 | 9.56813E-04 |
| 7 | 1.945177 | -6.827014E-02 | 5.908127E-02 | -8.965738E-02 | 6.926778E-02 | -2.938715E-02 | 6.165369E-03 | -4.885752E-04 |
| 8 | -1.566477 | -1.195002E-01 | 1.176086E-01 | -1.1416E-01 | 6.946864E-02 | -2.467856E-02 | 4.596713E-03 | -3.404033E-04 |
| 9 | -3.945608 | -4.405342E-02 | 4.943602E-02 | -3.695327E-02 | 1.601537E-02 | -3.767724E-03 | 3.670239E-04 | -4.046246E-06 |
| 10 | 9.466769 | -2.842747E-03 | 1.098178E-02 | -7.367216E-03 | 1.42321E-03 | 4.192753E-04 | -2.075023E-04 | 2.224316E-05 |
| 11 | -1.999109 | 1.167439E-02 | 2.687348E-03 | -1.096093E-02 | 9.060729E-03 | -2.7793E-03 | 3.767371E-04 | -1.9272E-05 |
| 12 | -4.43801 | -1E-01 | 7.673034E-02 | -4.286239E-02 | 1.54001E-02 | -3.024889E-03 | 2.992338E-04 | -1.181199E-05 |
| 13 | -0.6925868 | -3.778601E-02 | 3.941447E-03 | -7.947524E-04 | 1.97319E-04 | -3.647095E-05 | 3.659907E-06 | -1.464784E-07 |
| 14 | -5.3471 | -2.638376E-03 | -2.923733E-03 | 8.435767E-04 | -1.301442E-04 | 1.127261E-05 | -5.1123E-07 | 9.536448E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.713 | mm | 0.0189 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.52 | mm | 0.0602 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.305 | mm | 0.106 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.951 | mm | 0.0796 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.157 | mm | 0.0333 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.285 | mm | 0.0423 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.889 | mm | 0.0471 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -10.0326): focal length is at the 555 nm reference
  wavelength, the printed index 1.642/22.46 is d line; at 555 nm it is about 0.9% shorter.
