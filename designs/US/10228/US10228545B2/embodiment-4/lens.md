# Camera lens, 6 elements, 13.472 mm, f/1.8

- lens: US10228545B2/embodiment-4
- source: US10228545B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.472
- f_number: 1.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 13.472 mm at
f/1.8, with a half field of 20 degrees.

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
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.045 | air | stop |
| 2 | 4.177832246 | 3.342 | 1.565 / 58 | element 1, asphere |
| 3 | -9.61787951 | 0.053 | air | asphere |
| 4 | 71.36247508 | 0.343 | 1.661 / 20.4 | element 2, asphere |
| 5 | 5.941590375 | 0.95 | air | asphere |
| 6 | 19.73575335 | 0.502 | 1.514 / 56.8 | element 3, asphere |
| 7 | 3.972612214 | 0.321 | air | asphere |
| 8 | 6.049632416 | 0.3 | 1.607 / 26.6 | element 4, asphere |
| 9 | 12.26616556 | 2.967 | air | asphere |
| 10 | -13.05009885 | 1.342 | 1.661 / 20.4 | element 5, asphere |
| 11 | -4.72566111 | 0.096 | air | asphere |
| 12 | -3.208623598 | 0.484 | 1.565 / 54.5 | element 6, asphere |
| 13 | -11.67056964 | 0.1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 1.703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3213169 | 2.749899E-04 | 4.528526E-06 | 1.448662E-06 | -1.455003E-07 |
| 3 | -50 | 1.462353E-03 | -2.967185E-05 | -5.000845E-07 | 1.76469E-08 |
| 4 | 50 | -3.003593E-04 | 4.62024E-04 | 5.854529E-06 | -1.266494E-06 |
| 5 | -4.844017 | -7.920611E-04 | 1.283972E-03 | -9.063315E-05 | 1.785282E-05 |
| 6 | 47.14284 | -9.73839E-04 | -1.071698E-04 | 1.290443E-04 | -7.960472E-06 |
| 7 | 0.814257 | -1.709341E-02 | 5.554932E-04 | -1.168552E-04 | -4.764917E-06 |
| 8 | -6.729221 | -3.972226E-03 | -3.120887E-04 | 8.35089E-05 | -2.596437E-05 |
| 9 | -49.54068 | 6.179134E-03 | -2.656622E-04 | 2.207535E-04 | -2.276446E-05 |
| 10 | 13.42117 | -4.829538E-03 | -7.756697E-04 | 6.064779E-05 | -7.439329E-06 |
| 11 | -17.50805 | -6.270057E-03 | -6.0542E-04 | 6.109993E-05 | -3.430805E-06 |
| 12 | -9.133431 | -1.25057E-03 | -2.96885E-05 | 7.20022E-06 | -1.45297E-07 |
| 13 | -38.73936 | -5.270301E-04 | 1.272202E-05 | -1.013914E-05 | 2.966795E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.472 | mm | 0.0539 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.633 | mm | 0.0451 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.74 | mm | 0.0779 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.751 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.182 | mm | 0.153 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.437 | mm | 0.0835 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.971 | mm | 0.0638 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -9.82566): printed -9.740 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -9.826.
- **Doubtful value** `f_element5` (calculated 10.5321): printed 10.437 is the value at the 555 nm
  reference wavelength; the table's d-line index gives 10.532.
