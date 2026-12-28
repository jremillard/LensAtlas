# Telephoto lens, 11 elements, 87.284 mm, f/2.06

- lens: US9904040B2/example-5
- source: US9904040B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.284
- f_number: 2.06
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 2 aspheric surfaces. The focal length is 87.284 mm at f/2.06, with a half field
of 9.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.04217 | 3 | 1.51742 / 52.43 | element 1 |
| 2 | -416.45669 | 1.22 | air |  |
| 3 | 56.55825 | 7 | 1.497 / 81.54 | element 2 |
| 4 | -246.42222 | 0.1 | air |  |
| 5 | 49.87626 | 6.81 | 1.603 / 65.44 | element 3 |
| 6 | -117.49447 | 4 | 1.834 / 37.16 | element 4 |
| 7 | 63.73847 | 8 | air |  |
| 8 | infinity | 5 | air | stop |
| 9 | -95.63732 | 3.01 | 2.00272 / 19.32 | element 5 |
| 10 | -67.1906 | 1.65 | 1.53775 / 74.7 | element 6 |
| 11 | 36.59838 | 17 | air |  |
| 12 | -98.28826 | 2.75 | 1.55332 / 71.68 | element 7, asphere |
| 13 | -75 | 3 | air | asphere |
| 14 | 89.66312 | 8.01 | 1.6968 / 55.53 | element 8 |
| 15 | -33.71288 | 1.41 | 1.59551 / 39.24 | element 9 |
| 16 | 26.05104 | 8.5 | 1.755 / 52.32 | element 10 |
| 17 | -84.47282 | 4.258 | air |  |
| 18 | -27.4998 | 2 | 1.51633 / 64.14 | element 11 |
| 19 | -77.73467 | 26.039 | air |  |
| 20 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 21 | infinity | 2.0074 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.1422608E-05 | 9.7469924E-06 | 2.4521799E-07 | 1.3221296E-09 | -8.6693458E-10 | -1.0747008E-10 | -7.8994198E-12 |
| 13 | 0 | -1.1351787E-05 | 3.9502577E-06 | 3.4171182E-07 | -6.0449277E-09 | -1.6641184E-09 | -1.0934156E-10 | -3.762068E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -3.631976E-13 | -5.9314083E-15 | 1.1758217E-15 | 1.4712149E-16 | 1.0835327E-17 | 2.617446E-19 | -2.6169408E-20 |
| 13 | 1.914771E-15 | 5.0499868E-15 | 3.7424058E-16 | 3.7242945E-18 | -2.0585811E-18 | -2.9476744E-19 | -1.1098269E-20 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -4.8675474E-21 | -4.2571379E-22 | -1.1512165E-23 | 2.6949871E-24 |
| 13 | 5.0994173E-22 | 9.2017809E-23 | 3.646474E-24 | -4.1095806E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.284 | mm | 0.349 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 29.919 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
