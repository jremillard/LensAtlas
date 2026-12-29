# Camera lens, 6 elements, 6.02 mm, f/1.69

- lens: US10551597B2/embodiment-3
- source: US10551597B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 1.69
- half_field_deg: 30.429
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Telephoto lens assembly". It
has 6 elements and 2 aspheric surfaces. The focal length is 6.02 mm at f/1.69.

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
- Half field: 30.429 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.65 | 1.002 | 1.54 / 69 | element 1 |
| 2 | 3.36 | 4.001 | air |  |
| 3 | -3.6 | 1.879 | 1.92 / 32 | element 2 |
| 4 | -4.89 | 0.101 | air |  |
| 5 | infinity | 0.093 | air | stop |
| 6 | 12.43 | 1.645 | 1.53 / 76 | element 3 |
| 7 | -9.72 | 0.982 | air |  |
| 8 | 5.88 | 2.457 | 1.79 / 60 | element 4 |
| 9 | 12.34 | 0.424 | 1.93 / 20 | element 5 |
| 10 | 4.15 | 0.848 | air |  |
| 11 | 6.79 | 2.8 | 1.69 / 54 | element 6, asphere |
| 12 | -50.74 | 3.569 | air | asphere |
| 13 | infinity | 0.8 | 1.52 / 54.5 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.215 | -3.973E-04 | -2.314E-05 | -1.254E-05 | 3.389E-07 |
| 12 | -170 | 6.884E-06 | -1.018E-04 | -2.688E-06 | -2.03E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.0241 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
