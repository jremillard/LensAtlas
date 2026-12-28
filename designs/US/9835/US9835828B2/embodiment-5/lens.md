# Wide-angle lens, 5 elements, 2.872 mm, f/1.8

- lens: US9835828B2/embodiment-5
- source: US9835828B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.872
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 2.872 mm at f/1.8,
with a half field of 70 degrees.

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
- Half field: 70.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.986 | 8 | 1.617998 / 63.3959 | element 1 |
| 2 | 6.51036 | 10.50164 | air |  |
| 3 | -16.4871 | 3.704855 | 1.632 / 23.4 | element 2, asphere |
| 4 | 39.92855 | 0.096415 | air | asphere |
| 5 | infinity | 0.103798 | air | stop |
| 6 | 10.43694 | 1.892628 | 1.565 / 58 | element 3, asphere |
| 7 | -5.99334 | 0.05 | air | asphere |
| 8 | 3.92411 | 3.000401 | 1.565 / 58 | element 4, asphere |
| 9 | -5.70359 | 0.135004 | air | asphere |
| 10 | -6.12175 | 0.629304 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.84381 | 0.7 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 2.1628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 32.605077 | -2.92608E-03 | -1.17831E-05 | 5.31561E-05 | -8.44462E-06 | 7.43485E-07 | -5.21505E-12 |
| 4 | 24.689602 | -1.43322E-03 | 2.7907E-04 | 2.13513E-05 | -2.9462E-06 | -6.32108E-08 | 1.64885E-08 |
| 6 | -17.845907 | 3.24855E-03 | -2.71009E-04 | 2.78412E-05 | -5.57617E-06 | 1.2499E-11 | -2.6671E-16 |
| 7 | -2.217866 | -1.42451E-03 | 1.79245E-05 | -2.83657E-05 | -4.03031E-07 | 2.86041E-07 | -4.12385E-08 |
| 8 | -0.503414 | -1.03737E-03 | 1.73682E-04 | 3.99807E-06 | -2.43309E-06 | 2.64171E-07 | 7.22658E-09 |
| 9 | -2.42648 | -2.7225E-03 | 1.69583E-03 | -5.85812E-05 | -7.80553E-05 | 1.30969E-05 | -5.48989E-07 |
| 10 | 4.117109 | 2.70682E-03 | 6.32228E-04 | -2.01844E-04 | 1.28782E-05 | -2.46793E-06 | 5.79422E-07 |
| 11 | 3.027811 | 6.81434E-03 | -1.83641E-03 | 8.21925E-05 | -2.25961E-05 | 6.02923E-06 | -1.11235E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87199 | mm | 0.0115 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.9295 | mm | 0.0874 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.8663 | mm | 0.143 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.00919 | mm | 0.0561 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.62274 | mm | 0.037 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.03403 | mm | 0.0323 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.06827): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
