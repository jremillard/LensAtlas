# Camera lens, 10 elements, 12.309 mm, f/2.81

- lens: US10690893B2/example-1
- source: US10690893B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.309
- f_number: 2.81
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 12.309 mm at f/2.81, with a half field of
36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4932 | 2 | 1.85 / 22.73 | element 1 |
| 2 | 9.63677 | 3.714 | air |  |
| 3 | 34.50672 | 2 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 9.19393 | 6.907 | air | asphere |
| 5 | -13.79885 | 2.318 | 1.59522 / 67.73 | element 3 |
| 6 | -22.95501 | 0.825 | air |  |
| 7 | 40.04317 | 3.774 | 1.85001 / 33.64 | element 4 |
| 8 | -30.43609 | 9.306 | air |  |
| 9 | infinity | 2.463 | air | stop |
| 10 | 94.57214 | 2.652 | 1.81626 / 46.37 | element 5 |
| 11 | -32.98245 | 0.2 | air |  |
| 12 | 36.63451 | 0.9 | 1.62851 / 53.9 | element 6 |
| 13 | 16.17848 | 0.443 | air |  |
| 14 | 23.34929 | 5.964 | 1.497 / 81.54 | element 7 |
| 15 | -10.04173 | 1 | 1.85001 / 22.5 | element 8 |
| 16 | -16.17434 | 3.196 | air |  |
| 17 | -16.74115 | 1 | 1.81158 / 24.42 | element 9 |
| 18 | 209.7208 | 7.362 | air |  |
| 19 | 34.58466 | 6.5 | 1.69098 / 52.95 | element 10, asphere |
| 20 | -19.76736 | 5 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 6.883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.3552527E-18 | 3.9355827E-04 | 6.9337766E-05 | -2.8850279E-05 | 1.2611101E-06 | 4.9225199E-07 | -4.5212614E-08 |
| 4 | 0 | 0 | 2.9542696E-04 | 1.6913579E-04 | -4.7448467E-05 | -3.3372287E-06 | 2.186422E-06 | -5.2763019E-08 |
| 19 | 0 | -6.2743181E-20 | -1.2322284E-05 | -7.0252476E-06 | -2.4685147E-07 | 3.9212906E-07 | -1.7491411E-08 | -1.2389531E-08 |
| 20 | 0 | -2.5097273E-20 | 6.640784E-05 | -1.4190657E-05 | -1.5315236E-06 | 1.0545097E-06 | -3.2226118E-08 | -3.384919E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.6895954E-09 | 5.7076506E-10 | 3.0053952E-11 | -3.8999669E-12 | -1.572729E-13 | 1.5296232E-14 | 6.7172302E-16 |
| 4 | -5.1942602E-08 | 3.3892228E-09 | 6.6701277E-10 | -5.8100836E-11 | -4.9719701E-12 | 4.725281E-13 | 2.0550507E-14 |
| 19 | 1.1712211E-09 | 2.1626782E-10 | -2.758093E-11 | -2.2517787E-12 | 3.5040235E-13 | 1.3943471E-14 | -2.5542034E-15 |
| 20 | 2.673406E-09 | 6.0024405E-10 | -6.3465563E-11 | -6.3186032E-12 | 7.8747359E-13 | 3.9336972E-14 | -5.5122528E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -3.2320973E-17 | -1.7901424E-18 | 2.8482993E-20 | 2.0045261E-21 |
| 4 | -1.8903793E-15 | -3.8925702E-17 | 2.9978334E-18 | 1.5183364E-20 |
| 19 | -4.7363586E-17 | 1.0070367E-17 | 6.7898086E-20 | -1.6659363E-20 |
| 20 | -1.3393439E-16 | 2.0642013E-17 | 1.9240071E-19 | -3.2212415E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.309 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.543 | mm | 0.0502 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
