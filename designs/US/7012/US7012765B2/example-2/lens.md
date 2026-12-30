# Camera lens, 4 elements, 4.65 mm, f/4.12

- lens: US7012765B2/example-2
- source: US7012765B2
- example: Example 2, table 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 4.12
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 6 aspheric surfaces. The focal length is 4.65 mm at f/4.12, with a
half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.866 | 1.3 | 1.525 / 56.5 | element 1, asphere |
| 2 | -1.483 | 0.62 | air | asphere |
| 3 | -1.055 | 0.68 | 1.583 / 30 | element 2, asphere |
| 4 | -12.187 | 0.18 | air |  |
| 5 | -12.187 | 1.3 | 1.525 / 56.5 | element 3 |
| 6 | -1.966 | 0.15 | air | asphere |
| 7 | 2.126 | 0.75 | 1.525 / 56.5 | element 4, asphere |
| 8 | 1.97 | 1.17 | air | asphere |
| 9 | infinity | 0.47 | 1.5488 / 67 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 12 | infinity | 0.6948953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 45.7833 | -5.60287E-02 | -7.67818E-03 | -5.13585E-02 | 0 | 0 |
| 2 | 0.29564 | 1.82739E-02 | -5.57093E-03 | 8.32102E-03 | 0 | 0 |
| 3 | -0.486482 | 8.94269E-02 | -5.22611E-03 | 1.74987E-02 | 0 | 0 |
| 6 | -3.66691 | -4.88712E-02 | 1.87423E-02 | -4.38942E-03 | 6.83955E-04 | -4.79752E-05 |
| 7 | -1.37001 | -4.02812E-02 | 4.37933E-03 | -7.21601E-04 | 1.03046E-04 | -1.30196E-05 |
| 8 | -1.74223 | -4.36482E-02 | 5.11354E-03 | -4.07482E-04 | -3.85195E-06 | 8.75808E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
