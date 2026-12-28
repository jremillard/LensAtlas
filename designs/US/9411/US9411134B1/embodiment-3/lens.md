# Miniature camera lens, 5 elements, 2.74 mm, f/2.45

- lens: US9411134B1/embodiment-3
- source: US9411134B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.45
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.74 mm at f/2.45, with a half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.201 | 0.24 | 1.633 / 23.4 | element 1, asphere |
| 3 | 1.084 | 0.122 | air | asphere |
| 4 | 2.837 | 0.436 | 1.542 / 62.9 | element 2, asphere |
| 5 | -1.435 | 0.03 | air | asphere |
| 6 | -70.65 | 0.24 | 1.633 / 23.4 | element 3, asphere |
| 7 | 5.226 | 0.449 | air | asphere |
| 8 | -1.081 | 0.46 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.356 | 0.03 | air | asphere |
| 10 | 1.897 | 0.759 | 1.555 / 46.7 | element 5, asphere |
| 11 | 1.577 | 0.6 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.3604 | 2.4356E-02 | -4.1532E-01 | 1.3766E-01 | 2.0338E-01 | -2.0658E+00 | 1.7174E-08 | -8.3517E-10 |
| 3 | -4.9454 | 1.9284E-01 | -1.0986E+00 | 1.5465E+00 | -2.5663E+00 | -6.5288E-02 | 0 | 0 |
| 4 | -8.2264 | -7.4233E-02 | -1.1439E-01 | -7.4939E-02 | 3.3915E-01 | 4.8181E-01 | -8.9488E-01 | 0 |
| 5 | -6.1431 | -3.7223E-01 | 1.0835E+00 | -8.2111E+00 | 4.0244E+01 | -1.0807E+02 | 1.5041E+02 | -8.0907E+01 |
| 6 | -1 | -3.4306E-01 | 8.1156E-01 | -5.4264E+00 | 1.7293E+01 | -2.8855E+01 | 1.6094E+01 | 4.4967E+00 |
| 7 | -7.0093 | -3.2977E-01 | -9.3065E-03 | -5.1237E-01 | 1.0625E+00 | -1.2087E+00 | 4.3927E-01 | 7.2412E-01 |
| 8 | -4.135 | -7.1552E-02 | -9.2164E-01 | 3.7873E+00 | -7.5729E+00 | 9.8051E+00 | -6.9927E+00 | 1.9924E+00 |
| 9 | -2.1185 | -7.6368E-02 | -1.6927E-01 | 4.1038E-01 | 5.9615E-01 | -1.1965E+00 | 6.4074E-01 | -1.132E-01 |
| 10 | -13.129 | -1.4564E-01 | -1.7601E-01 | 3.6375E-01 | -1.7832E-01 | -3.8784E-02 | 5.8551E-02 | -1.3903E-02 |
| 11 | -1.4879 | -1.5471E-01 | -3.5968E-03 | 4.2901E-02 | -2.3471E-02 | 5.3174E-03 | -4.5571E-04 | -4.1745E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -86.89 | mm | 0.695 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.68 | mm | 0.0614 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -23.97 | mm | 0.192 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -107.7 | mm | 0.862 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -85.807): very weak element (printed -86.89, calc
  -85.81); rounded table values.
- **Doubtful value** `f_element5` (calculated -109.774): very weak element (printed -107.70, calc
  -109.77); rounded table values.
