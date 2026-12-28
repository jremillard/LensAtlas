# Camera lens, 10 elements, 31.74 mm, f/3.5

- lens: US12078781B2/example-10
- source: US12078781B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.74
- f_number: 3.5
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 31.74 mm at f/3.5, with a half field of
23.1 degrees.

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
- Half field: 23.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -111.2778 | 1.5 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 15.0001 | 3.32 | air | asphere |
| 3 | 17.8218 | 3.16 | 1.64769 / 33.79 | element 2 |
| 4 | -32.0694 | 3.4 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.0001 | 1.73 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -17.6666 | 1.61 | air | asphere |
| 8 | -31.898 | 1 | 1.86966 / 20.02 | element 4 |
| 9 | 45.563 | 5.39 | 1.497 / 81.54 | element 5 |
| 10 | -11.7704 | 0.1 | air |  |
| 11 | -384.0512 | 4.37 | 1.816 / 46.62 | element 6 |
| 12 | -15.591 | 1.5 | air |  |
| 13 | 161.2653 | 2.91 | 1.98613 / 16.48 | element 7 |
| 14 | -39.4883 | 0.71 | 1.744 / 44.79 | element 8 |
| 15 | 15 | 12.81 | air |  |
| 16 | 89.7975 | 4.95 | 1.58913 / 61.13 | element 9 |
| 17 | -16.2054 | 1.1 | 2.00069 / 25.46 | element 10 |
| 18 | -114.7094 | 18.39 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | -0.001622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.5935826E-04 | -1.412891E-05 | 2.8218522E-07 | -2.6627837E-09 | -2.3801046E-11 | 7.932879E-13 | -4.9898881E-15 |
| 2 | 0 | 4.6606745E-04 | -1.2208651E-05 | 6.7455835E-08 | 4.9251921E-09 | -1.0524455E-10 | -8.3715968E-13 | 2.9261964E-14 |
| 6 | 0 | 3.4710853E-04 | -1.7100394E-06 | -6.8000733E-08 | -2.279791E-09 | 5.677105E-11 | -1.1018988E-13 | -5.4663709E-15 |
| 7 | 0 | 4.8983577E-04 | 6.3200612E-07 | -5.6743247E-08 | -1.2213018E-09 | 2.6993023E-11 | 6.4314244E-14 | -2.2385052E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.74 | mm | 0.127 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
