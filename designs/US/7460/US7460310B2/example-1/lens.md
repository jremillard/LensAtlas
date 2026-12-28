# Camera lens, 7 elements, 7.93 mm, f/2.87

- lens: US7460310B2/example-1
- source: US7460310B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.93
- f_number: 2.87
- half_field_deg: 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 7 elements and 3 aspheric surfaces. The focal length is 7.93 mm at
f/2.87, with a half field of 15.13 degrees.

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
- Half field: 15.13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.423 | 1.55 | 1.883 / 40.8 | element 1, asphere |
| 2 | 6.314 | 1.85 | air | asphere |
| 3 | 10.326 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 28.197 | 17.54 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.33 | 2.5 | 1.80447 / 40.9 | element 3, asphere |
| 7 | 222.954 | 0.6 | 1.72825 / 28.5 | element 4 |
| 8 | 4.325 | 0.85 | air |  |
| 9 | 12.141 | 0.55 | 1.76182 / 26.5 | element 5 |
| 10 | 7.382 | 1.85 | 1.63854 / 55.4 | element 6 |
| 11 | -30.79 | 7.04 | air |  |
| 12 | 18.849 | 1.75 | 1.48749 / 70.2 | element 7 |
| 13 | -144.718 | 5.25 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.494894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -16.303 | 1.86896E-06 | -2.36716E-07 | 1.22911E-08 | -9.31092E-11 |
| 2 | -1.0487 | 2.13256E-04 | 3.10874E-07 | 1.71783E-08 | 3.75653E-10 |
| 6 | -0.292226 | -2.16462E-05 | 1.48039E-07 | 2.80255E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.93 | mm | 0.0317 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
