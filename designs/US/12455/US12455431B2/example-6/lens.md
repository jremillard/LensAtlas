# Camera lens, 9 elements, 8 mm, f/2.88

- lens: US12455431B2/example-6
- source: US12455431B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.88
- half_field_deg: 44.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 9 elements and 8 aspheric surfaces. The focal length is 8 mm
at f/2.88, with a half field of 44.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.623 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.24 | 0.4 | 1.51742 / 52.4 | element 1 |
| 2 | 3.506 | 3.66 | air |  |
| 3 | -7.157 | 0.35 | 1.51742 / 52.4 | element 2 |
| 4 | 8.131 | 1.37 | 1.90043 / 37.4 | element 3 |
| 5 | -10.178 | 0.8 | air |  |
| 6 | infinity | 0.8 | air | stop |
| 7 | 12.736 | 2.8 | 1.59201 / 67 | element 4, asphere |
| 8 | -7.907 | 0.14 | air | asphere |
| 9 | -11.376 | 0.35 | 1.80809 / 22.8 | element 5 |
| 10 | 11.376 | 0.57 | air |  |
| 11 | 14.397 | 1.37 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -9.529 | 1.7 | air | asphere |
| 13 | -34.193 | 0.4 | 1.963 / 24.1 | element 7 |
| 14 | 23.172 | 2.4 | air |  |
| 15 | 45.086 | 2.29 | 1.6707 / 19.3 | element 8, asphere |
| 16 | -40.653 | 0.5 | air | asphere |
| 17 | 11.289 | 0.8 | 1.5316 / 55.8 | element 9, asphere |
| 18 | 7.387 | 0.6 | air | asphere |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -1.75746E-03 | -4.64106E-06 | -2.08667E-05 | 0 | 0 | 0 |
| 8 | 0 | -5.39088E-03 | 3.4682E-04 | -2.18984E-05 | 0 | 0 | 0 |
| 11 | 0 | -3.25242E-03 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 7.18016E-05 | -1.64095E-04 | 7.39502E-06 | -2.03249E-07 | 0 | 0 |
| 15 | 0 | 1.64948E-03 | -1.11437E-04 | 4.29921E-06 | -9.3644E-08 | 1.10782E-09 | -5.68321E-12 |
| 16 | 0 | 1.79573E-03 | -1.15037E-04 | 2.82313E-06 | -2.42846E-08 | 8.10346E-12 | 0 |
| 17 | 0 | -4.54637E-03 | 1.22575E-04 | -1.07025E-06 | 0 | 0 | 0 |
| 18 | 0 | -5.80361E-03 | 1.52777E-04 | -1.63066E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.623 deg | 6.47 | mm | 0.129 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
