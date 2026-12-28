# Wide-angle lens, 6 elements, 2.731 mm, f/2

- lens: US9753259B2/embodiment-5
- source: US9753259B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.731
- f_number: 2
- half_field_deg: 90.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 2.731 mm at f/2,
with a half field of 90.05 degrees.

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
- Half field: 90.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.7125 | 1.948162 | 1.497 / 81.61 | element 1 |
| 2 | 7.8886 | 2.278267 | air |  |
| 3 | 11.97618 | 2.45277 | 1.565 / 58 | element 2, asphere |
| 4 | 3.27125 | 7.678807 | air | asphere |
| 5 | 6.83055 | 1.143514 | 1.85026 / 32.2 | element 3 |
| 6 | 52.83123 | 2.168908 | air |  |
| 7 | infinity | 0.613869 | air | stop |
| 8 | 40.58743 | 2.815528 | 1.565 / 58 | element 4, asphere |
| 9 | -4.03654 | 0.05 | air | asphere |
| 10 | -3.52936 | 0.42814 | 2.00272 / 19.32 | element 5 |
| 11 | -7.34922 | 1.081539 | air |  |
| 12 | 4.14836 | 4.775589 | 1.565 / 58 | element 6, asphere |
| 13 | 17.29949 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.713831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.927525 | 2.13966E-04 | -2.05886E-06 | -5.15866E-08 | -1.06716E-09 |
| 4 | -0.604339 | 4.54505E-05 | 1.85939E-05 | -9.01497E-07 | -1.67996E-07 |
| 8 | -32.086794 | -2.71924E-03 | -3.3557E-04 | 1.48631E-04 | -4.21909E-05 |
| 9 | 0.900289 | -1.018E-02 | 1.40865E-03 | -1.21578E-04 | 6.56126E-06 |
| 12 | -5.698577 | 1.13955E-03 | -2.5217E-05 | 1.81875E-06 | -3.27995E-08 |
| 13 | 7.307759 | 8.80338E-04 | -4.77208E-05 | -2.00898E-06 | 7.62651E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.731 | mm | 0.0109 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.7371 | mm | 0.134 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.8418 | mm | 0.0707 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.07105 | mm | 0.0726 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.62896 | mm | 0.053 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.11082 | mm | 0.0569 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.51001 | mm | 0.0681 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -7.17451): element of n=1.65 or 2.00 gives a focal
  length about 0.6-2% longer than printed, consistently; the printed value fits an index at 555 nm,
  not the listed one.
