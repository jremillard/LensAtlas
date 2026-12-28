# Camera lens, 9 elements, 30.9 mm, f/3.62

- lens: US12078781B2/example-11
- source: US12078781B2
- example: Example 11, TABLE-US-00031 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 3.62
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 30.9 mm at f/3.62, with a half field of 24.3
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
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.0022 | 1.5 | 1.72903 / 54.04 | element 1, asphere |
| 2 | 16.6738 | 2.53 | air | asphere |
| 3 | 17.0996 | 2.75 | 1.86966 / 20.02 | element 2 |
| 4 | -66.3155 | 3.17 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.1791 | 3 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -11.8426 | 0.51 | air | asphere |
| 8 | -22.7961 | 1 | 2.00272 / 19.32 | element 4 |
| 9 | 42.966 | 5.95 | 1.4139 / 100.82 | element 5 |
| 10 | -11 | 0.1 | air |  |
| 11 | 1204.0439 | 4.36 | 1.755 / 52.32 | element 6 |
| 12 | -14.9999 | 1.5 | air |  |
| 13 | 40.334 | 2.28 | 2.0509 / 26.94 | element 7 |
| 14 | 14.9999 | 14.32 | air |  |
| 15 | -496.9044 | 1.11 | 1.8515 / 40.78 | element 8 |
| 16 | 17.4486 | 5.53 | 1.95906 / 17.47 | element 9 |
| 17 | 337.4772 | 18.39 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.004648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.9009414E-04 | -3.321594E-05 | 1.272599E-06 | -3.8569418E-08 | 7.7202591E-10 | -8.7011268E-12 | 4.1291232E-14 |
| 2 | 0 | 7.5148841E-04 | -2.7142729E-05 | 6.2505233E-07 | -2.4967885E-09 | -4.11776E-10 | 1.2470919E-11 | -1.1709218E-13 |
| 6 | 0 | -1.401631E-04 | -3.1693013E-06 | 4.183259E-07 | -1.5131492E-08 | 9.6502373E-11 | 8.0924527E-12 | -1.6545061E-13 |
| 7 | 0 | 1.7845923E-04 | -1.6139836E-07 | 1.5215469E-07 | -2.2012549E-09 | -7.1359385E-11 | 3.3621663E-12 | -3.926098E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
