# Wide-angle lens, 5 elements, 2.583 mm, f/2.4

- lens: US10101567B2/embodiment-5
- source: US10101567B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.583
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system for electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.583 mm at f/2.4, with a half field of 70 degrees.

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
- Half field: 70.0003 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.0713015 | 1.123 | 1.565 / 58 | element 1, asphere |
| 2 | 10.73882962 | 9.941 | air | asphere |
| 3 | -17.51288505 | 1.342 | 1.565 / 58 | element 2, asphere |
| 4 | 6.057528058 | 3.379 | air | asphere |
| 5 | infinity | 0.023 | air | stop |
| 6 | 13.1152926 | 2.979 | 1.565 / 58 | element 3, asphere |
| 7 | -3.562236175 | 0.05 | air | asphere |
| 8 | 5.608987826 | 2.157 | 1.565 / 58 | element 4, asphere |
| 9 | -3.601823934 | 0.05 | air | asphere |
| 10 | -9.61887433 | 0.589 | 1.661 / 20.4 | element 5, asphere |
| 11 | 3.216343606 | 0.6 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.13 |  |
| 13 | infinity | 3.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.096638 | 1.423236E-05 | -4.688942E-09 | 1.105885E-12 | 3.681933E-13 |
| 2 | -0.1736442 | -3.198816E-04 | 5.498503E-07 | 2.980582E-09 | -3.181181E-11 |
| 3 | 4.616371 | 1.883255E-03 | 4.54343E-05 | -4.057059E-06 | 5.679644E-08 |
| 4 | -1.741697 | 9.548778E-03 | 4.725792E-04 | 2.2383E-05 | 1.637049E-05 |
| 6 | 49.20524 | -7.173599E-03 | -1.027153E-04 | -3.232394E-04 | 3.649625E-06 |
| 7 | -0.4090187 | 2.504421E-03 | -6.158708E-05 | -2.398587E-05 | 3.054398E-07 |
| 8 | -1.155536 | 9.150915E-04 | 4.423606E-04 | -5.138777E-05 | 5.763998E-07 |
| 9 | -2.76858 | 1.778559E-03 | -1.046906E-04 | -3.626403E-05 | 3.37066E-06 |
| 10 | -31.44677 | -3.566682E-03 | -8.243487E-04 | 9.531651E-05 | 2.236222E-06 |
| 11 | -1.673261 | 5.105067E-03 | -1.518376E-03 | 3.339651E-04 | -1.497535E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5825 | mm | 0.0103 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.868 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.781 | mm | 0.0622 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.284 | mm | 0.0423 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.228 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -3.58115): printed focal lengths are computed at the
  555 nm reference wavelength; the V=20.4 index is a d-line value.
