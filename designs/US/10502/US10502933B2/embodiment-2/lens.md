# Wide-angle lens, 7 elements, 3.433 mm, f/1.6

- lens: US10502933B2/embodiment-2
- source: US10502933B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.433
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 3.433 mm at
f/1.6, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.6166335 | 1.158 | 2.001 / 29.13 | element 1, conic |
| 2 | 6.721839156 | 11.781 | air | conic |
| 3 | -17.27020661 | 19.386 | 2.002 / 19.32 | element 2, asphere |
| 4 | -21.48152365 | 15.082 | air | asphere |
| 5 | infinity | 0.472 | air | stop |
| 6 | 10.98236675 | 6.16 | 1.517 / 64.2 | element 3, asphere |
| 7 | -10.19189014 | 2.627 | air | asphere |
| 8 | -18.77575846 | 0.733 | 2.002 / 19.32 | element 4, asphere |
| 9 | 10.88272273 | 0.277 | air | asphere |
| 10 | 9.669827151 | 3.254 | 1.517 / 64.2 | element 5, asphere |
| 11 | -46.01833307 | 0.244 | air | asphere |
| 12 | 12.63882227 | 3.896 | 1.731 / 40.5 | element 6, asphere |
| 13 | -12.99962017 | 0.127 | air | asphere |
| 14 | -18.60672136 | 2.687 | 1.821 / 24.06 | element 7, asphere |
| 15 | 43.0554211 | 2.324 | air | asphere |
| 16 | infinity | 1.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.286298 | 0 | 0 | 0 | 0 |
| 2 | -0.5742797 | 0 | 0 | 0 | 0 |
| 3 | -0.02137095 | -1.08188E-05 | -3.335007E-08 | 2.234052E-09 | -1.543543E-12 |
| 4 | 0.001961982 | 1.343369E-05 | 1.302784E-07 | -8.624401E-10 | 7.273375E-12 |
| 6 | 0.01182412 | -1.160078E-04 | -1.240242E-05 | 3.758659E-07 | -1.32297E-08 |
| 7 | -0.009836431 | 1.918672E-04 | -1.036921E-05 | 8.571783E-08 | -1.968699E-09 |
| 8 | 0 | -3.104472E-04 | -2.218569E-06 | 5.682569E-07 | -2.769705E-09 |
| 9 | 0 | -7.856332E-04 | 1.57607E-05 | -3.569113E-08 | 6.602437E-09 |
| 10 | 0 | -7.981293E-04 | 2.202758E-05 | -1.328514E-07 | 3.99682E-10 |
| 11 | 0 | 3.858082E-04 | -5.793615E-06 | 3.062593E-07 | -2.446035E-09 |
| 12 | 0 | 2.579404E-04 | -2.566156E-06 | 7.508047E-08 | -1.200773E-09 |
| 13 | 0 | 1.354636E-03 | -1.456878E-05 | 4.049443E-08 | -3.324346E-09 |
| 14 | 0 | 1.469066E-03 | -3.820589E-05 | 3.146218E-07 | -3.893071E-09 |
| 15 | 0 | 9.380311E-04 | -2.97211E-05 | 1.60091E-07 | -3.976035E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4327 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.774 | mm | 0.0862 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 68.873 | mm | 0.551 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.392 | mm | 0.0911 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.869 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.831 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.42 | mm | 0.0754 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -15.658 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 67.424), `f_element4` (calculated -6.79171),
  `f_element7` (calculated -15.5198): printed element focal length is 1-2% off for the high-index,
  high-dispersion glass; apparently computed at another wavelength than the listed index.
