# Camera lens, 9 elements, 30.53 mm, f/3.5

- lens: US12078781B2/example-8
- source: US12078781B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.53
- f_number: 3.5
- half_field_deg: 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.53 mm at f/3.5, with a half field of 24.4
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
- Half field: 24.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.116 | 1.52 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 19.2455 | 3.12 | air | asphere |
| 3 | 16.4031 | 2.73 | 1.95906 / 17.47 | element 2 |
| 4 | -343.6089 | 3 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.6458 | 1.44 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -15.0001 | 0.5 | air | asphere |
| 8 | -39.1819 | 1 | 2.1042 / 17.02 | element 4 |
| 9 | 27.8315 | 7.1 | 1.497 / 81.54 | element 5 |
| 10 | -11.6736 | 0.1 | air |  |
| 11 | 3882.5693 | 4.58 | 1.755 / 52.32 | element 6 |
| 12 | -15 | 1.5 | air |  |
| 13 | 32.6851 | 0.7 | 1.95375 / 32.32 | element 7 |
| 14 | 15.0001 | 13.01 | air |  |
| 15 | 114.7218 | 1.11 | 1.90043 / 37.37 | element 8 |
| 16 | 15.0206 | 4 | 1.95906 / 17.47 | element 9 |
| 17 | 51.3398 | 22.55 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.052316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0098274E-03 | -3.6799338E-05 | 1.2419018E-06 | -3.4763597E-08 | 6.6909886E-10 | -7.4169785E-12 | 3.5051332E-14 |
| 2 | 0 | 1.0030225E-03 | -2.6520142E-05 | 2.7913087E-07 | 1.6248232E-08 | -9.6237487E-10 | 2.1280573E-11 | -1.7683301E-13 |
| 6 | 0 | 2.7638047E-04 | -3.9704334E-06 | 4.9361998E-07 | -2.6734232E-08 | 4.8348746E-10 | 9.3699637E-15 | -6.8028293E-14 |
| 7 | 0 | 4.9755792E-04 | -2.1885206E-06 | 4.1050351E-07 | -1.8544479E-08 | 2.704501E-10 | 7.8257645E-13 | -3.9625027E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.53 | mm | 0.122 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
