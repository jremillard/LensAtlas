# Wide-angle lens, 5 elements, 1.637 mm, f/2.4

- lens: US9835828B2/embodiment-3
- source: US9835828B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.637
- f_number: 2.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 1.637 mm at f/2.4,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.10381 | 3.987681 | 1.59349 / 67 | element 1 |
| 2 | 8.02849 | 1.888867 | air |  |
| 3 | 8.6763 | 1.263001 | 1.565 / 58 | element 2, asphere |
| 4 | 2.07582 | 6.067796 | air | asphere |
| 5 | 4.85728 | 1.483846 | 1.544 / 55.9 | element 3, asphere |
| 6 | -18.6661 | 1.947349 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 4.79202 | 1.721188 | 1.565 / 58 | element 4, asphere |
| 9 | -1.63991 | 0.05 | air | asphere |
| 10 | -5.81032 | 0.675266 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.72688 | 0.5 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.664576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.561604 | -9.48305E-05 | -8.0913E-06 | -2.22454E-07 | -1.25388E-09 | 2.12795E-10 | -2.84873E-12 |
| 4 | -0.769902 | -3.73734E-04 | 1.79004E-05 | -8.08178E-06 | -7.15612E-07 | -2.65426E-08 | 4.45177E-10 |
| 5 | 1.891372 | -3.31859E-03 | 9.1762E-04 | -1.49506E-04 | 1.83726E-05 | -1.68483E-08 | 9.54242E-16 |
| 6 | 13.456665 | 5.6357E-03 | 1.71347E-03 | -4.01635E-04 | 8.52429E-05 | 2.49661E-08 | 2.37675E-15 |
| 8 | 5.869302 | -8.07898E-03 | -1.03092E-02 | 8.64127E-03 | -1.07801E-02 | 2.4989E-08 | 4.36061E-09 |
| 9 | -0.913048 | 4.02125E-02 | -5.79468E-02 | 2.44807E-02 | -6.08307E-03 | 8.37106E-09 | -1.04306E-09 |
| 10 | -27.195254 | -5.46897E-02 | -2.85402E-02 | 9.11427E-03 | -2.74455E-03 | -1.77469E-09 | -4.28806E-10 |
| 11 | -23.067663 | -1.30741E-02 | -4.28132E-03 | 1.72354E-03 | -2.12727E-04 | -7.24727E-08 | -9.16929E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63727 | mm | 0.00655 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.7336 | mm | 0.134 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.17235 | mm | 0.0414 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.22294 | mm | 0.0578 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.38671 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.36963 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -3.39831): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
