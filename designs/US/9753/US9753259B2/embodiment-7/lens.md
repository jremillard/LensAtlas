# Wide-angle lens, 6 elements, 3.734 mm, f/2.8

- lens: US9753259B2/embodiment-7
- source: US9753259B2
- example: Embodiment 7, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.734
- f_number: 2.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 3.734 mm at f/2.8,
with a half field of 60 degrees.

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
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.83945 | 0.57735 | 1.56384 / 60.7 | element 1 |
| 2 | 2.52696 | 1.482023 | air |  |
| 3 | 9.12695 | 3.276371 | 1.65 / 21.4 | element 2, asphere |
| 4 | 12.81628 | 0.049817 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 13.78383 | 1.259894 | 2.001 / 29.13 | element 3 |
| 7 | -3.79913 | 0.166918 | air |  |
| 8 | -3.45617 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | 4.61165 | 0.107861 | air | asphere |
| 10 | 6.40049 | 1.72256 | 1.565 / 58 | element 5, asphere |
| 11 | -4.0469 | 0.05 | air | asphere |
| 12 | -10.8812 | 0.646965 | 1.497 / 81.61 | element 6 |
| 13 | -5.66991 | 0.7 | air |  |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 4.410239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 5.421186 | 7.44705E-04 | 1.31143E-04 | -7.419E-06 | 1.61914E-06 |
| 4 | 34.081963 | 7.2419E-03 | -2.40196E-03 | 2.98968E-03 | -1.06068E-03 |
| 8 | -0.130464 | -2.18182E-05 | 2.84075E-04 | 1.655E-04 | 6.05544E-06 |
| 9 | -2.829009 | -1.61987E-03 | -4.35256E-05 | 3.73337E-05 | -2.34181E-06 |
| 10 | -1.354227 | -6.88071E-04 | 3.20238E-04 | 5.74429E-06 | 8.38341E-07 |
| 11 | -0.7875 | 9.61923E-04 | 3.06516E-04 | -4.07384E-06 | 1.36567E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.734 | mm | 0.0149 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.99728 | mm | 0.04 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 35.7892 | mm | 0.286 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.06725 | mm | 0.0245 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.97038 | mm | 0.0238 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.6518 | mm | 0.0372 | printed | TABLE-US-00029 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 22.8248 | mm | 0.183 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 36.1362), `f_element4` (calculated -2.99548): element
  of n=1.65 or 2.00 gives a focal length about 0.6-2% longer than printed, consistently; the printed
  value fits an index at 555 nm, not the listed one.
