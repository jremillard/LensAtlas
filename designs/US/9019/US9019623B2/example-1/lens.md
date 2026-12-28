# Camera lens, 8 elements, 36.17 mm, f/1.45

- lens: US9019623B2/example-1
- source: US9019623B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.17
- f_number: 1.45
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging zoom lens and imaging apparatus
including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 36.17 mm at
f/1.45, with a half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.767 | 4.7 | 1.755 / 52.3 | element 1 |
| 2 | 108.05 | 0.15 | air |  |
| 3 | 16.733 | 5.01 | 1.804 / 46.6 | element 2 |
| 4 | 25.973 | 0.2 | air |  |
| 5 | 27.72 | 1.35 | 1.69895 / 30.1 | element 3 |
| 6 | 10.424 | 6.27 | air |  |
| 7 | 37.345 | 1.1 | 1.60342 / 38 | element 4 |
| 8 | 25.375 | 2.73 | air |  |
| 9 | infinity | 3.2 | air | stop |
| 10 | -94.514 | 2.5 | 1.5176 / 63.5 | element 5, asphere |
| 11 | 45.548 | 0.45 | air | asphere |
| 12 | infinity | 6.72 | 1.883 / 40.8 | element 6 |
| 13 | -11.174 | 1.2 | 1.76182 / 26.5 | element 7 |
| 14 | -124.5 | 4.99 | 1.883 / 40.8 | element 8 |
| 15 | -20.516 | 17 | air |  |
| 16 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 17 | infinity | 3.131758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 1.4267934E-03 | -1.6625706E-03 | 7.1056683E-04 | -9.1063817E-05 | -6.7671475E-05 | 3.1530346E-05 | -2.7404199E-06 |
| 11 | -1 | 1.4075342E-03 | -1.5407051E-03 | 7.2833847E-04 | -1.3764849E-04 | -3.4723387E-05 | 2.1553742E-05 | -2.4723865E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | -1.2148981E-06 | 2.9053673E-07 | 6.3508375E-09 | -7.9573382E-09 | 4.5951622E-10 | 9.3989975E-11 | -9.7762088E-12 |
| 11 | -6.0987942E-07 | 1.7824931E-07 | -3.5081942E-09 | -3.6689473E-09 | 3.806084E-10 | 2.1235855E-11 | -5.4237286E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -4.3352953E-13 | 7.1170331E-14 | 2.5581917E-16 | -1.6083703E-16 |
| 11 | 1.6515932E-13 | 2.1078707E-14 | -1.6918406E-15 | 3.4763829E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.17 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.98 | mm | 0.0879 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.5 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
