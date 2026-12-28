# Miniature camera lens, 5 elements, 2.65 mm, f/2.45

- lens: US9411134B1/embodiment-5
- source: US9411134B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.65
- f_number: 2.45
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.65 mm at f/2.45, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.088 | air | stop |
| 2 | 1.201 | 0.24 | 1.639 / 23.5 | element 1, asphere |
| 3 | 0.974 | 0.069 | air | asphere |
| 4 | 1.792 | 0.409 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.727 | 0.03 | air | asphere |
| 6 | 6.624 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.41 | 0.483 | air | asphere |
| 8 | -1.081 | 0.4 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.606 | 0.03 | air | asphere |
| 10 | 0.839 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.844 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4309 | 2.4356E-02 | -3.3591E-01 | -5.92E-01 | 1.1825E+00 | -2.0658E+00 | 0 | 0 |
| 3 | -2.6651 | 1.028E-02 | -6.4708E-01 | 1.7915E+00 | -4.7084E+00 | -5.8453E-01 | 0 | 0 |
| 4 | -7.8242 | 9.9178E-02 | -1.8414E-02 | 7.1031E-01 | -2.9093E-01 | -1.5156E+00 | -8.9499E-01 | 0 |
| 5 | -90 | -1.8298E+00 | 1.4023E+01 | -8.3871E+01 | 3.4324E+02 | -8.6297E+02 | 1.2084E+03 | -7.0439E+02 |
| 6 | -90 | -1.8494E-01 | 2.8916E-01 | -1.0212E-01 | -7.2522E-01 | 1.6311E+00 | -1.5003E+00 | 0 |
| 7 | -7.0093 | -1.5937E-01 | -2.7711E-03 | -5.1237E-01 | 1.2537E+00 | -1.9641E+00 | 9.709E-01 | 0 |
| 8 | -23.589 | -8.665E-01 | 6.5529E+00 | -3.8846E+01 | 1.3033E+02 | -2.4969E+02 | 2.4738E+02 | -9.7186E+01 |
| 9 | -2.5141 | 2.5073E-01 | -1.3169E+00 | 2.2307E+00 | -4.9209E-01 | -3.2399E+00 | 3.8488E+00 | -1.2972E+00 |
| 10 | -2.0748 | -4.6362E-01 | 2.0106E-01 | 2.673E-01 | -4.5566E-01 | 2.7768E-01 | -7.8995E-02 | 8.7553E-03 |
| 11 | -2.3322 | -3.0604E-01 | 2.1369E-01 | -8.3745E-02 | 1.0813E-02 | 2.35E-03 | -8.3535E-04 | 6.0831E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.78 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.17 | mm | 0.0574 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
