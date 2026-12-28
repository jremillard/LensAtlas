# Zoom lens, 11 elements, 5 to 24 mm, f/3.4 to 3.24

- lens: US7180542B2/embodiment-3
- source: US7180542B2
- example: Embodiment 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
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
imaging lens device". It has 11 elements and 3 aspheric surfaces. The focal length is 5 to 24 mm at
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.4 | not given | 0.74 | 13.355 | 5.119 | 4.994 | 2.700881 |
| 2 | 15 | 3.24 | not given | 10.218 | 3.877 | 2.05 | 8.062 | 2.703653 |
| 3 | 24 | 3.24 | not given | 13.125 | 0.97 | 3.574 | 6.539 | 2.703701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.454 | 0.85 | 1.84666 / 23.82 | element 1 |
| 2 | 14.917 | 2.188 | air |  |
| 3 | infinity | 11.6 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 32.241 | 3.208 | 1.6228 / 56.88 | element 2 |
| 6 | -25.25 | 0.1 | air |  |
| 7 | 18.784 | 2.4 | 1.58913 / 61.11 | element 3 |
| 8 | 164.159 | d8 | air |  |
| 9 | -28.564 | 0.8 | 1.522 / 52.2 | element 4, asphere |
| 10 | 7.627 | 2.166 | air | asphere |
| 11 | -4.799 | 0.75 | 1.7545 / 51.57 | element 5 |
| 12 | -335.53 | 1.71 | 1.84666 / 23.82 | element 6 |
| 13 | -10.446 | d13 | air |  |
| 14 | infinity | 0.43 | air | stop |
| 15 | 14.447 | 1.52 | 1.834 / 37.34 | element 7 |
| 16 | 756.167 | 6.581 | air |  |
| 17 | 11.27 | 2.841 | 1.48749 / 70.44 | element 8 |
| 18 | -9.12 | 0.85 | 1.84666 / 23.82 | element 9 |
| 19 | 55.732 | d19 | air |  |
| 20 | 8.963 | 0.95 | 1.84506 / 23.66 | element 10, asphere |
| 21 | 6.451 | 0.943 | air |  |
| 22 | 8.132 | 3.188 | 1.54072 / 47.2 | element 11 |
| 23 | -16.953 | d23 | air |  |
| 24 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.6 | air |  |
| 26 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 2.0471287E-03 | -5.2314206E-05 | 1.8678759E-06 |
| 10 | 0 | 1.6370282E-03 | -7.7909254E-06 | 3.2476408E-06 |
| 20 | 0 | -1.0543001E-04 | 2.8497046E-06 | -1.7276234E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
- The last space at f=24 is not printed; it is the paraxial focus.
