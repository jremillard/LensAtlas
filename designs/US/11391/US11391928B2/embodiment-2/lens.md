# Telephoto lens, 6 elements, 28 mm, f/3

- lens: US11391928B2/embodiment-2
- source: US11391928B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3, with a half field of 10.8 degrees.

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
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.584 | 2.478 | 1.544 / 56 | element 1, asphere |
| 2 | 189.947 | 0.796 | air | asphere |
| 3 | 7.738 | 0.841 | 1.679 / 18.4 | element 2, asphere |
| 4 | 4.944 | 0.512 | air | asphere |
| 5 | 10.378 | 0.771 | 1.544 / 56 | element 3, asphere |
| 6 | 8.697 | 0.882 | air | asphere |
| 7 | infinity | -0.3 | air | stop |
| 8 | 60.581 | 2.4 | 1.544 / 56 | element 4, asphere |
| 9 | -24.833 | 0.138 | air | asphere |
| 10 | -40.502 | 1.311 | 1.686 / 18.4 | element 5, asphere |
| 11 | -22.745 | 0.346 | air | asphere |
| 12 | 4.749 | 1.078 | 1.544 / 56 | element 6, asphere |
| 13 | 3.688 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 4.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.24268 | 1.556E-04 | -9.5624E-06 | 2.4171E-06 | -1.621E-07 | 5.323E-09 | -6.5096E-11 | 0 |
| 2 | 50 | 7.0102E-04 | 7.1469E-05 | -1.2954E-06 | -2.8834E-07 | 2.1576E-08 | -4.2E-10 | 0 |
| 3 | -1.0415 | -4.1095E-03 | 6.9688E-04 | -7.5423E-05 | 4.6293E-06 | -1.4174E-07 | 1.6618E-09 | 0 |
| 4 | -0.10294 | -7.0986E-03 | 1.4425E-03 | -2.0313E-04 | 1.5617E-05 | -5.8811E-07 | 8.358E-09 | 0 |
| 5 | 2.4791 | -8.18E-04 | 7.1659E-04 | -1.0792E-04 | 8.0672E-06 | -2.41E-07 | -1.5982E-09 | 1.323E-10 |
| 6 | 1.1976 | -1.569E-05 | -2.5322E-05 | 7.4594E-07 | -6.0133E-08 | -1.4378E-08 | 3.9407E-10 | 0 |
| 8 | 50 | 5.194E-04 | 5.3868E-06 | -1.0579E-06 | 7.1991E-08 | 1.421E-08 | -3.9526E-10 | 0 |
| 9 | 30.437 | 9.3337E-04 | 1.0678E-04 | -2.2043E-05 | 3.8681E-06 | -3.5268E-07 | 2.1019E-08 | -5.2918E-10 |
| 10 | -90 | 2.8393E-03 | -4.9184E-04 | 7.3164E-05 | -7.3857E-06 | 4.5554E-07 | -1.2535E-08 | 6.804E-11 |
| 11 | -0.42244 | 2.4255E-03 | -6.4165E-04 | 1.1989E-04 | -1.4833E-05 | 1.1153E-06 | -4.47E-08 | 7.4293E-10 |
| 12 | -4.7037 | -2.0162E-03 | -4.272E-04 | 9.067E-05 | -1.2023E-05 | 1.0245E-06 | -4.71E-08 | 8.8737E-10 |
| 13 | -3.4033 | -2.1709E-03 | -3.1896E-05 | -2.1343E-07 | 1.1173E-06 | -8.8657E-08 | 1.9993E-09 | 8.3925E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.47 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.95 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -117.73 | mm | 0.942 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.72 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 73.41 | mm | 0.587 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -47.3 | mm | 0.378 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.8 deg | 5.42 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
