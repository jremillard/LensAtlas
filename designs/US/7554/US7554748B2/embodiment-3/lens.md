# Zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6

- lens: US7554748B2/embodiment-3
- source: US7554748B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 2.8 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 6
aspheric surfaces. The focal length is 4.5 to 9 mm at f/2.8 to 4.6, with a half field of 32 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 32 | 4.79 | 4.42 |
| 2 | 6.75 | 3.8 | 22.5 | 1.6 | 5.72 |
| 3 | 9 | 4.6 | 17.5 | 0 | 7.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.779 | 0.4 | 1.6779 / 55.2 | element 1, asphere |
| 2 | 6.376 | 1.13 | air | asphere |
| 3 | 7.725 | 0.61 | 1.7552 / 27.21 | element 2, asphere |
| 4 | 13.484 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.329 | 1.42 | 1.713 / 53.83 | element 3 |
| 7 | -16.414 | 0.29 | air |  |
| 8 | -2.381 | 0.55 | 1.80518 / 25.36 | element 4, asphere |
| 9 | -6.107 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0378E-02 | 4.78467E-05 | -2.81947E-05 | 0 |
| 2 | 0 | 2.64815E-03 | 1.968774E-03 | -5.08294E-05 | 0 |
| 3 | 0 | -2.3473E-02 | -4.26209E-05 | 1.27839E-04 | -2.91937E-06 |
| 4 | 0 | -1.9523E-02 | 9.9286822E-07 | 1.54088E-04 | -1.0544439E-05 |
| 8 | 0 | 8.1018E-02 | -1.3199E-02 | 1.08983E-03 | 0 |
| 9 | 0 | 8.3572E-02 | -4.92438E-03 | 4.38349E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- The telephoto d4 is printed as -2.56, which is impossible (it gives f of about 19 mm); it is read
  as 0, which gives f = 8.99 mm.
