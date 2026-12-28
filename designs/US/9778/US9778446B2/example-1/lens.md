# Wide-angle lens, 9 elements, 3.67 mm, f/2.88

- lens: US9778446B2/example-1
- source: US9778446B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.88
- half_field_deg: 54.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
9 elements and 5 aspheric surfaces. The focal length is 3.67 mm at f/2.88, with a half field of 54.8
degrees.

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
- Half field: 54.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6815 | 0.7 | 1.729157 / 54.68 | element 1 |
| 2 | 5.8808 | 2.8 | air |  |
| 3 | 35.7143 | 0.3 | 1.882023 / 37.22 | element 2, asphere |
| 4 | 6.9411 | 1.2 | air | asphere |
| 5 | 10 | 1.7 | 1.95906 / 17.47 | element 3 |
| 6 | 22.0922 | 13.762 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 6.4426 | 2 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 62.1837 | 0.1 | air |  |
| 10 | 14.0536 | 1.61 | 1.592824 / 68.63 | element 5 |
| 11 | -24.3953 | 0.4 | 1.688931 / 31.07 | element 6 |
| 12 | 6.2482 | 0.6 | air |  |
| 13 | 5.5555 | 1.7 | 1.497103 / 81.56 | element 7, asphere |
| 14 | -11.2487 | 1.014 | air |  |
| 15 | -1230.1702 | 0.9 | 1.820798 / 42.71 | element 8 |
| 16 | 10 | 3.025 | air | asphere |
| 17 | -250.0225 | 2 | 1.772499 / 49.6 | element 9 |
| 18 | -13.6843 | 2.595 | air |  |
| 19 | infinity | 0.8 | 1.516798 / 64.2 |  |
| 20 | infinity | 0.500976 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.2471921E-03 | 8.2377649E-04 | -2.9253968E-05 | -7.3766154E-05 | 1.6367046E-05 | -1.5745968E-06 | 1.0493931E-07 |
| 4 | 0 | 1.217094E-03 | 6.9454669E-04 | -1.1498703E-04 | -2.2351372E-05 | -2.5134499E-06 | 6.086057E-07 | 1.5819689E-07 |
| 8 | 0 | 0 | -1.111643E-04 | 0 | -3.5641574E-06 | 0 | -2.1998583E-06 | 0 |
| 13 | 0 | 0 | -1.3595713E-03 | 0 | -4.4907634E-05 | 0 | 6.0641999E-06 | 0 |
| 16 | 0 | 0 | 1.2919375E-03 | 0 | -3.7999191E-05 | 0 | 1.5261989E-05 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -2.4865E-08 | 6.1694579E-09 | -5.0572454E-10 |
| 4 | -1.1672548E-07 | 2.8380961E-08 | -2.4196924E-09 |
| 8 | 4.0840696E-07 | 0 | -2.4053563E-08 |
| 13 | -1.4160486E-06 | 0 | 8.8304837E-08 |
| 16 | -2.9221059E-06 | 0 | 1.7878791E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
