# Optical disc lens or collimator, 6 elements, 6.787 mm, f/2.4

- lens: US9804364B2/example-1
- source: US9804364B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.787
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by KANTATSU CO., LTD. from the patent "Image pickup lens". It has
6 elements and 12 aspheric surfaces. The focal length is 6.787 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.138 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.74 | 1.501 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -10.827 | 0.276 | air | asphere |
| 3 | infinity | -0.036 | air | stop |
| 4 | 5.966 | 0.948 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.359 | 0.073 | air | asphere |
| 6 | 10.079 | 0.6 | 1.6142 / 25.58 | element 3, asphere |
| 7 | 3 | 0.834 | air | asphere |
| 8 | 11.941 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 6.908 | 0.487 | air | asphere |
| 10 | -23.73 | 1.64 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.971 | 0.523 | air | asphere |
| 12 | -31.902 | 1.145 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.3 | 1.3 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.733E-03 | 1.132E-04 | 1.48E-05 | 0 | 0 | 0 | 0 |
| 2 | 0 | 2.693E-03 | -6.532E-04 | 2.544E-04 | 0 | 0 | 0 | 0 |
| 4 | -3.812 | 5.451E-03 | -1.799E-03 | 8.832E-05 | 3.312E-05 | 0 | 0 | 0 |
| 5 | 7.606 | 1.323E-02 | -7.707E-03 | 1.901E-03 | -5.9E-05 | 0 | 0 | 0 |
| 6 | 0 | -4.971E-03 | -9.176E-04 | -8.682E-04 | 5.769E-04 | -7.352E-05 | 0 | 0 |
| 7 | -5.136 | -2.875E-03 | 5.801E-03 | -2.407E-03 | 4.991E-04 | -3.913E-05 | 0 | 0 |
| 8 | 0 | 0 | 6.271E-04 | 8.846E-04 | -1.351E-04 | 3.432E-06 | 0 | 0 |
| 9 | 0 | 0 | 1.683E-04 | 1.958E-04 | -1.229E-05 | 1.109E-07 | 0 | 0 |
| 10 | 0 | 0 | -1.314E-04 | -2.682E-04 | 6.259E-05 | -4.129E-06 | 0 | 0 |
| 11 | -4.42 | 0 | 3.362E-03 | -5.815E-04 | 8.53E-05 | -4.867E-06 | -7.135E-08 | 9.809E-09 |
| 12 | 0 | 0 | 8.831E-04 | -1.567E-05 | 3.531E-08 | -4.004E-08 | 2.18E-09 | -3.098E-11 |
| 13 | -7.13 | 0 | 9.295E-04 | -7.617E-05 | 3.601E-06 | -8.993E-08 | 9.318E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.787 | mm | 0.0271 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
