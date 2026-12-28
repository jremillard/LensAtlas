# Wide-angle lens, 7 elements, 3.492 mm, f/2

- lens: US9857565B2/embodiment-7
- source: US9857565B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.492
- f_number: 2
- half_field_deg: 87.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 3.492 mm at f/2,
with a half field of 87.7 degrees.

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
- Half field: 87.6999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.6527873 | 1.218 | 1.487 / 70.44 | element 1 |
| 2 | 6.44226073 | 4.129 | air |  |
| 3 | -38.77791062 | 1.289 | 1.497 / 81.61 | element 2 |
| 4 | 4.045973521 | 7.074 | air |  |
| 5 | 5.734141092 | 1.889 | 1.497 / 81.61 | element 3 |
| 6 | -13.26040653 | -0.306 | air |  |
| 7 | infinity | 0.356 | air | stop |
| 8 | 14.25869603 | 2.558 | 1.565 / 58 | element 4, asphere |
| 9 | -9.910868769 | 1.584 | air | asphere |
| 10 | -53.60190288 | 0.331 | 2.003 / 19.32 | element 5 |
| 11 | 7.900163926 | 1.38 | air |  |
| 12 | 524.2904599 | 1.669 | 1.497 / 81.61 | element 6 |
| 13 | -6.940390056 | 1.915 | air |  |
| 14 | 8.980311108 | 3.178 | 1.497 / 81.61 | element 7 |
| 15 | 29.33961205 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 9.963978 | -9.870321E-04 | -9.40908E-06 | 1.789373E-06 | -2.006256E-07 |
| 9 | -24.87857 | -6.903493E-04 | 3.295341E-04 | -2.02369E-05 | 1.206645E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4923 | mm | 0.014 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.674986 | mm | 0.133 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.282311 | mm | 0.0583 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.311417 | mm | 0.0665 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.726642 | mm | 0.0858 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.785403 | mm | 0.0543 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.765758 | mm | 0.11 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 24.699182 | mm | 0.198 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal lengths of the elements.
- **Doubtful value** `f_element5` (calculated -6.84631): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
