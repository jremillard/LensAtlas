# Camera lens, 7 elements, 11.91 mm, f/2.9

- lens: US9261673B2/example-1
- source: US9261673B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.91
- f_number: 2.9
- half_field_deg: 27.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and 14
aspheric surfaces. The focal length is 11.91 mm at f/2.9, with a half field of 27.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.933 | 1.07 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -930.893 | -0.035 | air | asphere |
| 3 | infinity | 0.112 | air | stop |
| 4 | 18.923 | 0.311 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.803 | 0.113 | air | asphere |
| 6 | 9.618 | 1.053 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -26.477 | 1.108 | air | asphere |
| 8 | -4.816 | 1.452 | 1.5346 / 56.1 | element 4, asphere |
| 9 | -4.88 | 0.1 | air | asphere |
| 10 | -20.892 | 1.258 | 1.6355 / 24 | element 5, asphere |
| 11 | -16.143 | 1.269 | air | asphere |
| 12 | 10.109 | 1.086 | 1.6355 / 24 | element 6, asphere |
| 13 | 5.202 | 0.858 | air | asphere |
| 14 | 6.128 | 1.015 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 3.566 | 0.7 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.258E-03 | -1.716E-04 | -8.402E-05 | 7.188E-06 | -1.727E-07 | -5.544E-08 | -4.827E-09 |
| 2 | 0 | 1.813E-02 | -1.657E-02 | 5.66E-03 | -9.632E-04 | 3.919E-05 | 9.322E-06 | -9.282E-07 |
| 4 | 0 | 2.004E-02 | -2.109E-02 | 7.483E-03 | -1.366E-03 | 7.946E-05 | 1.008E-05 | -1.275E-06 |
| 5 | 0 | 1.328E-02 | -1.197E-02 | 2.756E-03 | -3.323E-04 | 9.334E-06 | 1.543E-06 | 6.238E-09 |
| 6 | 0 | 1.412E-02 | -7.356E-03 | 1.464E-03 | -1.635E-04 | 9.896E-06 | 3.578E-07 | -7.427E-08 |
| 7 | 0 | -4.229E-03 | -6.81E-04 | 2.136E-04 | -1.64E-05 | -8.553E-07 | -3.664E-07 | 1.57E-08 |
| 8 | 0 | -7.525E-03 | 4.344E-04 | 1.46E-04 | -4.222E-05 | -2.416E-07 | 2.207E-07 | 2.681E-08 |
| 9 | 0 | -1.153E-03 | 4.237E-04 | -3.266E-06 | 1.184E-06 | -1.703E-06 | 6.357E-08 | 2.051E-08 |
| 10 | 0 | -2.682E-03 | -4.429E-04 | -8.312E-05 | 2.024E-06 | -9.278E-07 | -1.69E-08 | 5.362E-09 |
| 11 | 0 | -2.77E-03 | -5.065E-04 | 7.597E-06 | -1.21E-06 | 3.92E-08 | 4.009E-09 | -4.901E-11 |
| 12 | 0 | -7.263E-03 | -2.582E-06 | -1.576E-06 | 3.658E-07 | 1.955E-08 | 6.544E-10 | -1.041E-10 |
| 13 | 0 | -7.953E-03 | 1.117E-04 | 1.769E-06 | -1.619E-07 | 1.22E-09 | -7.531E-11 | 1.176E-12 |
| 14 | 0 | -1.499E-02 | 4.386E-04 | 4.879E-07 | 1.022E-07 | -2.511E-09 | -4.879E-10 | 6.044E-12 |
| 15 | -5.275 | -7.965E-03 | 3.077E-04 | -7.619E-06 | 1.795E-07 | 8.605E-09 | -5.893E-10 | 8.607E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.91 | mm | 0.0476 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
