# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-26
- source: US5283693A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 18.055 | 8.55 | 36.128304 |
| 2 | 49.5 | 5.2 | not given | 8.471 | 17.987 | 36.129251 |
| 3 | 68 | 5.6 | not given | 1.5 | 30.951 | 36.1325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1834.862 | 1.504 | 1.765 / 46.25 | element 1, asphere |
| 2 | 18.672 | 4.527 | air |  |
| 3 | 40.685 | 4.067 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 140.085 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.143 | 6.062 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -176.676 | 4.309 | air |  |
| 8 | -57.34 | 2.873 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 751.654 | d9 | air | asphere |
| 10 | 41.872 | 2 | 1.7552 / 27.51 | element 5 |
| 11 | 34.346 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.5961E-05 | -1.526E-07 | 1.4008E-09 | -4.7044E-12 | 1.083E-14 |
| 3 | 0 | -8.9656E-05 | 1.8076E-08 | -3.0808E-09 | -1.4042E-11 | -2.2451E-14 |
| 4 | 0 | -8.3561E-05 | 2.0055E-07 | -7.596E-09 | 5.7365E-11 | -2.2853E-13 |
| 6 | 0 | -8.3804E-06 | -3.1801E-08 | 4.1529E-10 | -5.6527E-12 | 4.6781E-14 |
| 8 | 0 | 6.5119E-05 | 9.9479E-08 | -6.0175E-09 | -3.0295E-12 | -1.5496E-13 |
| 9 | 0 | 1.425E-04 | 3.2988E-07 | 2.0824E-09 | -1.704E-11 | -4.0877E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- For surface 6 the patent prints A11 = 0.46781E-13 where all other surfaces have A12. It is taken
  as A12.
