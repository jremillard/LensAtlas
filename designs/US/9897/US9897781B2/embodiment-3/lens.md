# Wide-angle lens, 7 elements, 4.073 mm, f/1.2

- lens: US9897781B2/embodiment-3
- source: US9897781B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.073
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 4.073 mm at
f/1.2, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.9997 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.40133837 | 1.716 | 1.497 / 81.61 | element 1 |
| 2 | 9.932393935 | 6.737 | air |  |
| 3 | -22.33719647 | 2.122 | 1.565 / 58 | element 2, asphere |
| 4 | 6.774084101 | 1.472 | air | asphere |
| 5 | 15.49175359 | 15.579 | 1.607 / 26.6 | element 3, asphere |
| 6 | -19.20213905 | 0.221 | air | asphere |
| 7 | infinity | 0.76 | air | stop |
| 8 | 12.15746159 | 5 | 1.565 / 58 | element 4, asphere |
| 9 | -12.83818398 | 1.497 | air | asphere |
| 10 | -12.64589864 | 1.377 | 1.65 / 21.4 | element 5, asphere |
| 11 | 13.08320588 | 1.687 | air | asphere |
| 12 | 14.37224366 | 5.168 | 1.565 / 58 | element 6, asphere |
| 13 | -16.54725972 | 2.545 | air | asphere |
| 14 | 8.065132104 | 7.406 | 1.565 / 58 | element 7, asphere |
| 15 | 28.49003863 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 2.348889 | -1.182208E-05 | 5.426783E-07 | 4.475908E-09 | -4.161117E-11 | -1.180298E-14 | 9.639764E-18 |
| 4 | -2.36152 | -1.03144E-04 | -2.498537E-06 | 8.661101E-09 | 6.178067E-10 | -2.782527E-14 | 3.094953E-25 |
| 5 | -8.850587 | 1.557048E-05 | -2.674831E-06 | -7.946457E-09 | 8.051102E-10 | 8.862199E-14 | 2.275737E-25 |
| 6 | -6.936826 | 1.80107E-05 | 3.849728E-06 | -7.518252E-08 | 2.30965E-09 | 8.176189E-15 | 2.649399E-25 |
| 8 | -0.01750149 | 7.687312E-06 | 1.08974E-06 | -3.507886E-08 | -7.130409E-10 | 6.310603E-22 | 3.047631E-25 |
| 9 | 0.1707057 | 1.140726E-05 | -1.033002E-06 | -1.393543E-08 | 1.793438E-10 | 2.659169E-14 | 2.811816E-25 |
| 10 | -0.9206934 | 4.668289E-06 | -3.982126E-06 | 4.140777E-08 | 2.559176E-09 | 6.713022E-14 | 3.366123E-25 |
| 11 | 0.6722985 | -2.163193E-04 | 5.186734E-06 | 4.27938E-08 | 4.514768E-10 | -7.876439E-14 | 4.323412E-26 |
| 12 | -5.868891 | 6.192281E-05 | 2.222481E-06 | 3.267713E-08 | -5.157315E-10 | -6.06302E-14 | 1.688275E-16 |
| 13 | 2.752487 | -1.728445E-05 | 4.484376E-06 | 1.039445E-08 | -4.43897E-12 | 3.617237E-14 | 4.231256E-17 |
| 14 | -1.041756 | -1.15343E-04 | 2.329331E-06 | -3.188175E-08 | -6.107938E-10 | 5.78312E-15 | -1.17573E-21 |
| 15 | 9.040217 | 9.109488E-04 | -4.98955E-05 | -3.584557E-07 | 2.337844E-08 | 2.494689E-22 | 3.083166E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.073 | mm | 0.0163 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.557 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.935 | mm | 0.0715 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.911 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.876 | mm | 0.095 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.607 | mm | 0.0769 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.444 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 17.547 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -9.68868): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
