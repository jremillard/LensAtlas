# Miniature camera lens, 3 elements, 1.34 mm, f/2.46

- lens: US9690073B2/embodiment-5
- source: US9690073B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.34
- f_number: 2.46
- half_field_deg: 38.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.34 mm at
f/2.46, with a half field of 38.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.834 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.102 | air |  |
| 2 | infinity | -0.08312 | air | stop |
| 3 | 0.49281 | 0.2905 | 1.535 / 56.05 | element 1, asphere |
| 4 | 1.06545 | 0.21304 | air | asphere |
| 5 | -0.96594 | 0.2424 | 1.535 / 56.05 | element 2, asphere |
| 6 | -0.45709 | 0.03527 | air | asphere |
| 7 | 16.05009 | 0.29395 | 1.535 / 56.05 | element 3, asphere |
| 8 | 0.64146 | 0.109 | air | asphere |
| 9 | infinity | 0.21 | air |  |
| 10 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.0201824 | 2.73779E-01 | -1.74068E+01 | 1.22816E+03 | -3.35987E+04 | 4.95528E+05 | -3.90842E+06 | 1.30544E+07 |
| 4 | 9.55965 | 9.36063E-01 | 6.83878E+00 | -9.31427E+02 | 3.32362E+04 | -5.79704E+05 | 4.95867E+06 | -1.6327E+07 |
| 5 | -44.102 | -3.97557E+00 | 2.79159E+01 | 1.39349E+03 | -5.27979E+04 | 7.72144E+05 | -5.01063E+06 | 3.64087E+06 |
| 6 | -12.3809 | -9.99887E+00 | 1.81093E+02 | -2.00026E+03 | 1.50954E+04 | -7.0687E+04 | 1.84693E+05 | -2.22351E+05 |
| 7 | -15353 | -2.47339E+00 | 1.54556E+01 | -5.09297E+01 | 1.29379E+02 | -2.55156E+02 | 2.71245E+02 | -6.02299E+01 |
| 8 | -6.45641 | -2.76537E+00 | 1.48443E+01 | -6.18536E+01 | 1.6743E+02 | -2.67187E+02 | 1.81948E+02 | 9.99102E+01 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 1.14092E+08 | -4.19185E+08 |
| 6 | 3.64341E+04 | 8.63213E+04 |
| 7 | -6.24963E+01 | -2.79496E+00 |
| 8 | -2.46729E+02 | 1.15666E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.452 | mm | 0.0116 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.387 | mm | 0.0111 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.254 | mm | 0.01 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
