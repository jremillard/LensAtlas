# Wide-angle lens, 7 elements, 3.743 mm, f/1.8

- lens: US9857565B2/embodiment-6
- source: US9857565B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.743
- f_number: 1.8
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 3.743 mm at f/1.8,
with a half field of 89.95 degrees.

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
- Half field: 89.9539 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.90606989 | 1.166 | 1.723 / 37.99 | element 1 |
| 2 | 5.973933923 | 4.39 | air |  |
| 3 | -15.8193348 | 1.324 | 1.487 / 70.44 | element 2 |
| 4 | 5.709377272 | 2.193 | air |  |
| 5 | 11.27962849 | 9.104 | 1.806 / 33.27 | element 3 |
| 6 | -9.735919902 | -0.436 | air |  |
| 7 | infinity | 0.486 | air | stop |
| 8 | 9.475255149 | 4.617 | 1.565 / 58 | element 4, asphere |
| 9 | -5.590309202 | 0.05 | air | asphere |
| 10 | -9.993664538 | 0.652 | 2.003 / 19.32 | element 5 |
| 11 | 8.995075177 | 1.722 | air |  |
| 12 | 26.0920536 | 2.825 | 1.497 / 81.61 | element 6 |
| 13 | -9.253197006 | 0.283 | air |  |
| 14 | 9.369000324 | 3.151 | 1.954 / 32.32 | element 7 |
| 15 | 14.15308998 | 1.2 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 1.978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -23.56112 | 2.712847E-03 | -3.634951E-04 | 2.57621E-05 | -1.194274E-06 |
| 9 | -1.305624 | -5.714542E-05 | -5.616452E-05 | 6.06468E-07 | -7.390165E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7433 | mm | 0.015 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.485 | mm | 0.0839 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.414 | mm | 0.0673 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.998681 | mm | 0.064 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.977 | mm | 0.0558 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.599 | mm | 0.0368 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.088 | mm | 0.113 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 21.852965 | mm | 0.175 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.64012): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
