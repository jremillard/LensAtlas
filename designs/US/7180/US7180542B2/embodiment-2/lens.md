# Zoom lens, 12 elements, 5 to 24 mm, f/3.4 to 3.24

- lens: US7180542B2/embodiment-2
- source: US7180542B2
- example: Embodiment 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 24
- f_number: 3.4 to 3.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device and digital camera having the
imaging lens device". It has 12 elements and 5 aspheric surfaces. The focal length is 5 to 24 mm at
f/3.4 to 3.24. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.4 | not given | 0.74 | 12.947 | 7.22 | 2.047 | 1.103795 |
| 2 | 15 | 3.24 | not given | 10.019 | 3.669 | 2.057 | 7.21 | 1.108973 |
| 3 | 24 | 3.24 | not given | 12.717 | 0.97 | 3.601 | 5.665 | 1.111303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.325 | 0.85 | 1.84666 / 23.82 | element 1 |
| 2 | 15.888 | 2.025 | air |  |
| 3 | infinity | 11.6 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 35.391 | 3.035 | 1.63854 / 55.62 | element 2 |
| 6 | -26.543 | 0.1 | air |  |
| 7 | 16.974 | 2.515 | 1.58913 / 61.11 | element 3 |
| 8 | 151.53 | d8 | air |  |
| 9 | -38.77 | 0.8 | 1.522 / 52.2 | element 4, asphere |
| 10 | 6.55 | 2.062 | air | asphere |
| 11 | -4.749 | 0.75 | 1.7545 / 51.57 | element 5 |
| 12 | 73.988 | 1.71 | 1.84666 / 23.82 | element 6 |
| 13 | -11.055 | d13 | air |  |
| 14 | infinity | 0.43 | air | stop |
| 15 | 16.559 | 1.509 | 1.78831 / 47.32 | element 7 |
| 16 | -74.508 | 6.564 | air |  |
| 17 | 12.712 | 2.956 | 1.48749 / 70.44 | element 8 |
| 18 | -8.644 | 0.85 | 1.84666 / 23.82 | element 9 |
| 19 | -45.947 | d19 | air |  |
| 20 | 7.626 | 0.95 | 1.84506 / 23.66 | element 10, asphere |
| 21 | 5.238 | 1 | air |  |
| 22 | 6.734 | 2.366 | 1.58267 / 46.43 | element 11 |
| 23 | 185.136 | d23 | air |  |
| 24 | -23 | 2 | 1.5251 / 56.38 | element 12, asphere |
| 25 | -16.473 | 0.45 | air | asphere |
| 26 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.6 | air |  |
| 28 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 1.864068E-03 | -4.1315515E-05 | 1.5957856E-06 |
| 10 | 0 | 1.5462609E-03 | -1.0995458E-05 | 5.4077447E-06 |
| 20 | 0 | 9.1946129E-05 | 2.318329E-06 | 2.3697079E-07 |
| 24 | 0 | -8.4583166E-04 | 7.564255E-05 | -7.6037481E-06 |
| 25 | 0 | -3.059535E-04 | 5.5919456E-05 | -6.7864381E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
- The last space at f=24 is not printed; it is the paraxial focus.
