# Camera lens, 9 elements, 31.17 mm, f/3.49

- lens: US12078781B2/example-7
- source: US12078781B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.17
- f_number: 3.49
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 31.17 mm at f/3.49, with a half field of 24
degrees.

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
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.3887 | 1.52 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 15 | 2.3 | air | asphere |
| 3 | 17.2987 | 2.78 | 1.89286 / 20.36 | element 2 |
| 4 | -71.2257 | 2.84 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.8926 | 3 | 1.8061 / 40.73 | element 3, asphere |
| 7 | -15 | 0.5 | air | asphere |
| 8 | -29.6707 | 1 | 2.1042 / 17.02 | element 4 |
| 9 | 37.724 | 6.23 | 1.43875 / 94.66 | element 5 |
| 10 | -11 | 0.1 | air |  |
| 11 | -454.0531 | 4.45 | 1.816 / 46.62 | element 6 |
| 12 | -14.9999 | 1.5 | air |  |
| 13 | 34.4034 | 0.7 | 1.91082 / 35.25 | element 7 |
| 14 | 15 | 13.93 | air |  |
| 15 | 426.0337 | 1.11 | 2.0509 / 26.94 | element 8 |
| 16 | 15 | 5.2 | 2.1042 / 17.02 | element 9 |
| 17 | 104.522 | 20.86 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.02436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.4700613E-04 | -2.3286621E-05 | 6.2518974E-07 | -9.0945153E-09 | -4.5966648E-11 | 3.5302045E-12 | -3.3846493E-14 |
| 2 | 0 | 6.1666034E-04 | -2.004112E-05 | 3.03478E-07 | 3.7338917E-09 | -3.0068723E-10 | 5.39732E-12 | -3.0028815E-14 |
| 6 | 0 | -1.8751975E-05 | -4.4756989E-06 | 3.2051659E-07 | -8.6836156E-09 | -3.1960964E-10 | 2.0533008E-11 | -3.0659933E-13 |
| 7 | 0 | 2.8918021E-04 | -9.927082E-07 | 1.5664277E-07 | -3.8562553E-09 | -4.4144242E-11 | 3.5014115E-12 | -4.5253572E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.17 | mm | 0.125 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
