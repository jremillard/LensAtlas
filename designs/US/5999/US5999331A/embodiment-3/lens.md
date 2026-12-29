# Zoom lens, 5 elements, 20.6 to 39 mm, f/5.64 to 7.09

- lens: US5999331A/embodiment-3
- source: US5999331A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 39
- f_number: 5.64 to 7.09
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 20.6 to 39 mm at f/5.64 to 7.09. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 20.6 | 5.64 | not given | 6.272 | 5.499964 |
| 2 | 28.3 | 6.2 | not given | 3.343 | 13.245578 |
| 3 | 39 | 7.09 | not given | 1.193 | 24.008846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.057 | 1.4 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -18.598 | 1.6 | air | asphere |
| 3 | infinity | 1.5 | air | stop |
| 4 | -16.29 | 1 | 1.80518 / 25.43 | element 2 |
| 5 | -19.967 | 0.1 | air |  |
| 6 | 53.611 | 2.6 | 1.48749 / 70.44 | element 3 |
| 7 | -7.324 | d7 | air |  |
| 8 | -79.385 | 2.5 | 1.5251 / 56.38 | element 4, asphere |
| 9 | -35.666 | 4.296 | air | asphere |
| 10 | -7.05 | 0.8 | 1.757 / 47.71 | element 5 |
| 11 | -26.144 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.3712E-04 | 6.2339E-05 | -8.3672E-06 | 7.6826E-07 | -2.7472E-08 | 0 |
| 2 | 0 | 9.3935E-04 | 1.5469E-05 | 8.8057E-07 | 1.2334E-07 | -9.9052E-09 | 0 |
| 8 | 0 | 2.4954E-04 | -1.561E-05 | 1.2143E-06 | -4.5018E-08 | 7.7937E-10 | -4.5239E-12 |
| 9 | 0 | 6.553E-05 | -5.802E-06 | 2.7587E-07 | -6.3112E-09 | -4.8824E-12 | 1.0643E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 28.3 | mm | 0.113 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
