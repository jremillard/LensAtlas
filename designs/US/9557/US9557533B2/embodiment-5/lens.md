# Wide-angle lens, 5 elements, 3.093 mm, f/2

- lens: US9557533B2/embodiment-5
- source: US9557533B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.093
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.093 mm at f/2,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.96726 | 0.348735 | 1.565 / 58 | element 1, asphere |
| 2 | 4.63529 | 0.046245 | air | asphere |
| 3 | infinity | 0.286974 | air | stop |
| 4 | -33.7622 | 0.508366 | 1.565 / 58 | element 2, asphere |
| 5 | -2.58414 | 0.407255 | air | asphere |
| 6 | -0.89704 | 0.340099 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.09423 | 0.05 | air | asphere |
| 8 | -7.6297 | 0.948985 | 1.565 / 58 | element 4, asphere |
| 9 | -1.4764 | 0.50063 | air | asphere |
| 10 | -6.37848 | 0.317812 | 1.565 / 54.5 | element 5, asphere |
| 11 | 1.86871 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.317202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.799905 | -5.86506E-02 | 2.45141E-02 | -1.94743E-01 | 1.49974E-01 | -1.70001E-02 | -1.17111E-01 |
| 2 | 9.508162 | -2.01847E-02 | -4.34688E-02 | -1.23419E-01 | 4.83008E-01 | -9.35383E-01 | 5.57579E-01 |
| 4 | 50 | -9.24282E-02 | -8.33318E-02 | 4.55566E-02 | -4.76926E-01 | 7.54173E-01 | -7.68245E-01 |
| 5 | -22.549663 | -2.50622E-01 | 5.05485E-02 | -8.11137E-02 | -1.40739E-01 | 2.5036E-01 | -1.6644E-01 |
| 6 | -0.40798 | 9.2407E-02 | 8.37104E-03 | 3.26026E-02 | 3.72024E-02 | -3.56015E-02 | 4.03856E-02 |
| 7 | -1.078471 | 7.45502E-02 | -1.0242E-02 | 9.62499E-03 | 2.20977E-03 | -9.68495E-03 | 4.67709E-03 |
| 8 | -43.793037 | -3.77545E-02 | 1.09626E-02 | -7.44444E-03 | -6.9353E-04 | 6.28811E-04 | 2.25539E-05 |
| 9 | -0.432105 | 2.01069E-02 | 5.93556E-03 | 1.89755E-03 | 2.8435E-04 | -1.66454E-04 | 1.86947E-05 |
| 10 | -26.284287 | -9.33066E-02 | 2.72943E-02 | -2.33288E-03 | -2.21697E-04 | 3.43707E-05 | -3.78787E-06 |
| 11 | -6.508799 | -3.82167E-02 | 6.33388E-03 | -5.30397E-04 | 5.15219E-06 | 1.61329E-06 | -1.80627E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09313 | mm | 0.0124 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.75799 | mm | 0.0461 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.90828 | mm | 0.0393 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.9481 | mm | 0.192 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.05923 | mm | 0.0245 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.51443 | mm | 0.0201 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
