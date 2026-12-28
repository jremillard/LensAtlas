# Camera lens, 9 elements, 30.89 mm, f/3.49

- lens: US12078781B2/example-3
- source: US12078781B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.89
- f_number: 3.49
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.89 mm at f/3.49, with a half field of 24.6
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
- Half field: 24.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.93 | 1.5 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 15 | 3.37 | air | asphere |
| 3 | 18.1918 | 2.63 | 1.92286 / 20.88 | element 2 |
| 4 | -81.2719 | 3 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.4614 | 1.44 | 1.8061 / 40.73 | element 3, asphere |
| 7 | -15 | 1.67 | air | asphere |
| 8 | -23.7908 | 1 | 1.98613 / 16.48 | element 4 |
| 9 | 38.8893 | 4.97 | 1.497 / 81.54 | element 5 |
| 10 | -11.5847 | 0.1 | air |  |
| 11 | 23910.0224 | 4.54 | 1.83481 / 42.74 | element 6 |
| 12 | -14.9999 | 1.5 | air |  |
| 13 | 40.2266 | 0.7 | 2.001 / 29.13 | element 7 |
| 14 | 15 | 12.74 | air |  |
| 15 | -57.7386 | 1.11 | 1.755 / 52.32 | element 8 |
| 16 | 18.0869 | 6.6 | 1.85896 / 22.73 | element 9 |
| 17 | -72.8501 | 21.12 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.008958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.4714088E-04 | -1.5615669E-05 | 4.1506773E-07 | -7.6869176E-09 | 6.7294383E-11 | 2.0356341E-13 | -5.8944597E-15 |
| 2 | 0 | 4.046883E-04 | -1.2677685E-05 | 1.3238055E-07 | 2.9595909E-09 | -1.1801299E-10 | 1.0898817E-12 | 1.2687969E-15 |
| 6 | 0 | 2.6821123E-04 | -1.0047025E-06 | 2.1100312E-07 | -1.4086352E-08 | 2.2172185E-10 | -8.4032538E-14 | -1.5510424E-14 |
| 7 | 0 | 5.1191122E-04 | 1.3165953E-06 | 1.437089E-07 | -7.9812603E-09 | 6.7894349E-11 | 1.2999462E-12 | -1.7303065E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.89 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
