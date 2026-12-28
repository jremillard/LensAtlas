# Camera lens, 6 elements, 1 mm, f/2.2

- lens: US8508855B2/table-9
- source: US8508855B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Projection lens and projection-type display
apparatus using the lens". It has 6 elements and 4 aspheric surfaces. The focal length is 1 mm at
f/2.2, with a half field of 17.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 72.0303 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -0.368 | 0.079 | 1.5101 / 56.2 | element 1, asphere |
| 3 | 0.729 | 0.045 | air | asphere |
| 4 | 0.746 | 0.186 | 1.7725 / 49.6 | element 2 |
| 5 | -1.05 | 0.014 | air |  |
| 6 | 0.36 | 0.195 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 0.775 | 0.101 | air | asphere |
| 8 | -0.775 | 0.054 | 1.8467 / 23.8 | element 4 |
| 9 | 0.864 | 0.04 | air |  |
| 10 | -31.396 | 0.143 | 1.713 / 53.9 | element 5 |
| 11 | -0.595 | 0.108 | air |  |
| 12 | infinity | 0.807 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.072 | air |  |
| 14 | 1.146 | 0.18 | 1.8061 / 40.9 | element 6 |
| 15 | infinity | 0.064 | air |  |
| 16 | infinity | 0.108 | 1.5163 / 64.1 |  |
| 17 | infinity | 0.007328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.86139E+00 | 1.84013E+01 | -7.80155E+01 | 1.52393E+02 | 5.81402E+01 | -1.61795E+03 | 3.99994E+03 |
| 3 | 0 | -4.54589E+00 | 1.63763E+01 | 2.08185E+01 | -7.77149E+01 | -1.54453E+02 | -1.34723E+02 | 1.44825E+03 |
| 6 | 0 | -2.85002E+00 | 0 | 9.60284E+00 | 0 | 1.41061E+00 | 0 | -3.05437E+02 |
| 7 | 0 | 2.74349E+00 | 0 | 1.98322E+01 | 0 | -1.0277E+02 | 0 | 5.92258E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
