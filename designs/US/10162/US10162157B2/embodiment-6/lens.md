# Camera lens, 7 elements, 12.735 mm, f/1.6

- lens: US10162157B2/embodiment-6
- source: US10162157B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.735
- f_number: 1.6
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 12.735 mm at
f/1.6, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.973 | air | stop |
| 2 | 4.968101946 | 2.593 | 1.565 / 58 | element 1, asphere |
| 3 | 27.48705714 | 0.05 | air | asphere |
| 4 | 6.439955554 | 0.445 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.13894355 | 1.079 | air | asphere |
| 6 | 7.183399436 | 0.398 | 1.583 / 30.2 | element 3, asphere |
| 7 | 7.047502098 | 0.464 | air | asphere |
| 8 | 13.14158239 | 1.266 | 1.565 / 58 | element 4, asphere |
| 9 | 81.06220952 | 1.633 | air | asphere |
| 10 | -24.0646246 | 1.087 | 1.64 / 23.3 | element 5, asphere |
| 11 | -7.333592711 | 0.358 | air | asphere |
| 12 | -33.3370455 | 0.92 | 1.583 / 30.2 | element 6, asphere |
| 13 | 7.524036279 | 0.216 | air | asphere |
| 14 | 8.928204847 | 1.132 | 1.607 / 26.6 | element 7, asphere |
| 15 | 7.200664007 | 1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.05219626 | -5.467945E-05 | -3.237865E-06 | 1.297648E-07 | -3.974113E-08 |
| 3 | -6.842887 | -2.459583E-04 | -1.18594E-05 | 2.668918E-06 | -6.035427E-08 |
| 4 | -0.2817088 | -6.026961E-03 | 2.803447E-04 | 3.474776E-06 | -3.675583E-07 |
| 5 | 0.2300609 | -7.148339E-03 | 3.184261E-04 | -2.921596E-06 | 7.04057E-08 |
| 6 | -0.2026055 | -4.980403E-03 | 1.916247E-04 | -2.457163E-05 | 1.312472E-06 |
| 7 | -3.345805 | -5.94589E-03 | 1.559549E-04 | -1.05526E-05 | 1.071031E-06 |
| 8 | -17.21279 | -2.265891E-03 | -2.701198E-04 | 3.590447E-05 | -8.469606E-07 |
| 9 | 26.28676 | -2.063995E-03 | -2.368797E-04 | 1.886941E-05 | -7.180368E-07 |
| 10 | 39.7173 | 1.068655E-04 | -2.491712E-04 | -1.110971E-05 | -6.4257E-09 |
| 11 | 1.751278 | 1.132525E-03 | -2.827112E-05 | -2.175342E-05 | 1.138806E-06 |
| 12 | 50 | -6.415275E-03 | -2.37776E-05 | 1.048913E-05 | -3.345874E-07 |
| 13 | -11.97987 | -2.584385E-03 | -3.748319E-06 | 1.849831E-06 | -5.518224E-08 |
| 14 | -50 | -2.953212E-03 | 6.321523E-05 | 1.517537E-06 | -6.632441E-08 |
| 15 | -25.43751 | -4.044823E-03 | 1.028798E-04 | -2.936629E-08 | -2.845261E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.7353 | mm | 0.0509 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.271 | mm | 0.0822 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.829 | mm | 0.151 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7579.87 | mm | 60.6 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.487 | mm | 0.22 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.949 | mm | 0.128 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.38 | mm | 0.083 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -81.037 | mm | 0.648 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -18.9859): printed focal lengths are computed at the
  555 nm reference wavelength; the table's low-Abbe index is a d-line value.
- **Doubtful value** `f_element3` (calculated 8129.66): nearly powerless element (f about 7600),
  tiny index or rounding differences change it by hundreds.
