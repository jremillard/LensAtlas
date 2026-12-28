# Wide-angle lens, 6 elements, 3.142 mm, f/1.2

- lens: US9857564B2/embodiment-2
- source: US9857564B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.142
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 6 elements and 4 aspheric surfaces. The focal length is 3.142 mm at f/1.2,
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
| 1 | 80.79571753 | 7.977 | 1.497 / 81.61 | element 1 |
| 2 | 16.5032441 | 5.738 | air |  |
| 3 | 81.81332063 | 4.731 | 1.723 / 37.99 | element 2 |
| 4 | 8.917013206 | 6.526 | air |  |
| 5 | -16.31990429 | 29.055 | 1.565 / 54.5 | element 3, asphere |
| 6 | -13.44374771 | 1.601 | air | asphere |
| 7 | infinity | 0.217 | air | stop |
| 8 | 9.514743494 | 11.856 | 1.497 / 81.61 | element 4 |
| 9 | -17.54741064 | 0.05 | air |  |
| 10 | -64.29834269 | 1.201 | 1.661 / 20.4 | element 5, asphere |
| 11 | 7.656746036 | 0.05 | air | asphere |
| 12 | 7.480703945 | 7.137 | 1.497 / 81.61 | element 6 |
| 13 | -18.63421507 | 0.6 | air |  |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 1.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.840407 | -1.849545E-04 | -1.719081E-06 | -3.738848E-09 | -5.820017E-11 |
| 6 | -3.203636 | -9.850446E-05 | 5.34376E-07 | -2.246461E-09 | 4.831461E-12 |
| 10 | 50 | -3.302623E-04 | -1.454056E-05 | 3.043141E-07 | -2.198225E-09 |
| 11 | 0.2479092 | -8.171152E-05 | -1.433917E-05 | 1.94726E-07 | 4.551927E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.142 | mm | 0.0126 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -43.428 | mm | 0.347 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.155 | mm | 0.113 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.908 | mm | 0.231 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.497 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.193 | mm | 0.0815 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.787 | mm | 0.0943 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -10.2827): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
