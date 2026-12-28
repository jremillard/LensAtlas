# Miniature camera lens, 7 elements, 5.44 mm, f/2.2

- lens: US9541730B2/example-2
- source: US9541730B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.44
- f_number: 2.2
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 5.44 mm at f/2.2, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.037 | 0.916 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 17.722 | 0.056 | air | asphere |
| 3 | 89.558 | 0.297 | 1.6355 / 24 | element 2, asphere |
| 4 | 9.329 | 0.397 | air | asphere |
| 5 | -43.041 | 0.579 | 1.6355 / 24 | element 3, asphere |
| 6 | 252.636 | 0.291 | air | asphere |
| 7 | -4.082 | 0.78 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -2.345 | 0.037 | air | asphere |
| 9 | 30.893 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 9.99 | 0.208 | air | asphere |
| 11 | 7.396 | 0.561 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 7.529 | 0.236 | air | asphere |
| 13 | 35.369 | 0.5 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.585 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.832 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.278E-03 | -1.344E-03 | -6.049E-04 | -9.928E-04 | 5.549E-04 | -3.389E-04 | -1.053E-04 |
| 2 | 0 | -7.369E-02 | 3.182E-02 | -2.362E-04 | -2.772E-03 | -1.452E-03 | -2.374E-04 | 3.103E-04 |
| 3 | 0 | -8.231E-02 | 6.611E-02 | -5.107E-03 | -3.861E-03 | -5.837E-04 | 5.444E-04 | 1.194E-04 |
| 4 | 0 | -2.913E-02 | 4.127E-02 | -2.459E-03 | -2.343E-03 | 1.134E-03 | 2.487E-04 | 3.403E-04 |
| 5 | 0 | -5.27E-02 | 3.67E-03 | -1.855E-03 | 9.253E-04 | 6.531E-04 | 5.241E-05 | 3.456E-05 |
| 6 | 0 | -1.418E-02 | 2.764E-03 | 6.929E-04 | -1.418E-04 | -2.387E-05 | 2.459E-04 | -2.662E-05 |
| 7 | 0 | 3.184E-02 | -6.312E-03 | 5.993E-03 | -2.065E-04 | -3.225E-03 | 1.791E-03 | -3.069E-04 |
| 8 | 0 | 9.352E-03 | 9.939E-03 | -3.373E-04 | -3.412E-03 | 2.668E-03 | -6.963E-04 | 5.389E-05 |
| 9 | 0 | -4.199E-02 | 7.392E-03 | -5.501E-03 | -1.11E-04 | 9.072E-04 | -2.104E-04 | 1.245E-05 |
| 10 | 0 | -3.196E-02 | -8.737E-04 | 3.452E-05 | 2.494E-05 | 1.701E-05 | 2.379E-06 | -6.898E-07 |
| 11 | 0 | -3.494E-02 | 9.838E-04 | 1.285E-04 | 1.041E-05 | 1.781E-06 | 3.14E-07 | -1.017E-07 |
| 12 | 0 | -1.149E-02 | 1.483E-04 | -8.259E-05 | -4.43E-06 | -1.733E-06 | -1.292E-07 | 3.717E-08 |
| 13 | 0 | -2.715E-02 | 8.014E-03 | -1.326E-03 | 1.028E-04 | -1.206E-05 | 1.663E-06 | -7.748E-08 |
| 14 | 0 | -4.908E-02 | 9.595E-03 | -1.765E-03 | 2.358E-04 | -2.026E-05 | 9.64E-07 | -1.996E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.44 | mm | 0.0218 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
