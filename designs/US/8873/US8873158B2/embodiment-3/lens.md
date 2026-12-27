# Zoom lens, 7 elements, 3.71 to 17.88 mm, f/2.84 to 6.08

- lens: US8873158B2/embodiment-3
- source: US8873158B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.88
- f_number: 2.84 to 6.08
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 4 aspheric surfaces. The focal length is 3.71 to 17.88 mm at
f/2.84 to 6.08. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.84 | not given | 16.08 | 3.22 | 3.15 |
| 2 | 9.35 | 3.98 | not given | 4.93 | 9.89 | 3.1 |
| 3 | 17.88 | 6.08 | not given | 1.43 | 19.9 | 3.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.123 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.587 | 1.72 | air | asphere |
| 3 | 9.005 | 1.6 | 2.14352 / 17.8 | element 2 |
| 4 | 15.203 | d4 | air |  |
| 5 | 5.879 | 1.3 | 1.883 / 40.8 | element 3, asphere |
| 6 | 47.019 | 0.2 | air |  |
| 7 | 7.484 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | -19.726 | 0.4 | 2.00069 / 25.5 | element 5 |
| 9 | 4.223 | 0.54 | air |  |
| 10 | 26.114 | 1 | 1.883 / 40.8 | element 6 |
| 11 | -18.947 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -98.523 | 1.6 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -14.626 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 28.5563 | 1.2074E-04 | 1.53578E-06 | -3.05476E-08 | 1.74873E-11 | 2.69089E-12 |
| 2 | -2.14357 | 1.24873E-03 | -9.2252E-06 | 5.07448E-07 | -1.21724E-08 | 2.31457E-11 |
| 5 | -0.100914 | -2.66821E-04 | -3.80277E-06 | -5.18226E-07 | 5.11737E-08 | 0 |
| 13 | -46.5118 | -1.09598E-04 | -5.43218E-06 | 3.22289E-07 | -6.60458E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.35 | mm | 0.0374 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.02 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.88 | mm | 0.0715 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.94 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 3.91635). The patent means something else, or the number was misread.
