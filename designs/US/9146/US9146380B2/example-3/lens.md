# Miniature camera lens, 7 elements, 6.53 mm, f/2.3

- lens: US9146380B2/example-3
- source: US9146380B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.53
- f_number: 2.3
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.53 mm at f/2.3, with a half field of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.747 | 1.096 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -48.045 | -0.033 | air | asphere |
| 3 | infinity | 0.103 | air | stop |
| 4 | 12.736 | 0.319 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.015 | 0.064 | air | asphere |
| 6 | 7.63 | 0.448 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -38.331 | 0.913 | air | asphere |
| 8 | -3.541 | 0.41 | 1.6355 / 24 | element 4, asphere |
| 9 | -3.373 | 0.048 | air | asphere |
| 10 | -174.656 | 0.853 | 1.6355 / 24 | element 5, asphere |
| 11 | 11.683 | 0.192 | air | asphere |
| 12 | 5.52 | 1.236 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 5.007 | 0.379 | air | asphere |
| 14 | 5.697 | 1.681 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 3.8 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.897E-03 | -6.882E-04 | -2.528E-04 | 1.272E-05 | 7.916E-07 | -7.723E-07 | -1.108E-07 |
| 2 | 0 | 1.231E-02 | -1.421E-02 | 5.376E-03 | -1.049E-03 | 9.008E-05 | -2.426E-05 | -3.424E-07 |
| 4 | 0 | 1.223E-02 | -1.934E-02 | 8.101E-03 | -1.519E-03 | 2.061E-05 | -2.114E-05 | 3.333E-06 |
| 5 | 0 | 6.11E-03 | -1.198E-02 | 3.663E-03 | -4.14E-04 | -1.961E-04 | 1.129E-05 | 2.827E-06 |
| 6 | 0 | 1.789E-02 | -2.105E-03 | 1.206E-03 | -8.461E-05 | 8.494E-06 | -5.253E-08 | -2.102E-06 |
| 7 | 0 | 9.372E-04 | 1.895E-03 | 8.351E-04 | -4.931E-04 | 1.468E-04 | 4.91E-05 | -2.035E-05 |
| 8 | 0 | -1.456E-02 | 1.261E-03 | 8.563E-05 | -1.452E-04 | 5.646E-06 | 6.631E-06 | 5.902E-07 |
| 9 | 0 | -1.1E-02 | 1.78E-03 | 2.576E-04 | 3.745E-05 | -2.163E-05 | 3.806E-06 | 3.019E-06 |
| 10 | 0 | -7.203E-03 | -9.866E-04 | -2.549E-04 | 1.481E-05 | 2.102E-06 | 1.421E-06 | -7.331E-07 |
| 11 | 0 | -5.885E-03 | -1.203E-03 | 1.088E-04 | 3.387E-06 | 3.204E-07 | -4.44E-08 | -3.595E-09 |
| 12 | 0 | -1.182E-02 | -2.329E-04 | -1.016E-05 | 1.296E-06 | 4.016E-07 | 2.805E-08 | -4.028E-09 |
| 13 | 0 | -1.028E-02 | 2.672E-05 | 2.75E-07 | 1.701E-07 | -4.949E-08 | 2.449E-09 | -1.387E-11 |
| 14 | 0 | -2.193E-02 | 1.281E-03 | -2.166E-05 | -2.434E-07 | -3.365E-10 | 1.103E-11 | 7.932E-12 |
| 15 | -4.029 | -6.845E-03 | 2.887E-04 | -1.088E-05 | 2.093E-07 | 1.102E-08 | -5.572E-10 | 6.186E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.53 | mm | 0.0261 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
