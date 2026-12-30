# Viewfinder, 4 elements, 52.1 to 50.27 mm

- lens: US8014074B2/example-1
- source: US8014074B2
- example: Example 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.1 to 50.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and 4 aspheric surfaces. The focal length is 52.1 to
50.27 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 14, diameter 10.
- Field: object heights up to 13.1.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | F-number | half field (deg) | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 52.1 | not given | not given | 2.56 | 1.55 |
| 2 | 54.15 | not given | not given | 0.7 | 4.01 |
| 3 | 50.27 | not given | not given | 4.35 | 0.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 83.25 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.52 | air |  |
| 6 | -668.731 | 1.75 | 1.58306 / 30.2 | element 1 |
| 7 | 54.163 | d7 | air | asphere |
| 8 | 26.782 | 4.68 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -91.305 | d9 | air |  |
| 10 | 19.444 | 5.34 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -72.745 | 3.6 | air |  |
| 12 | -57.942 | 2 | 1.49171 / 57.4 | element 4, asphere |
| 13 | 13.758 | 22 | air |  |
| 14 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2.57764 | 1.28915E-06 | -1.26118E-08 | -2.55424E-10 | 1.04289E-12 |
| 8 | -1.03529 | 1.90417E-05 | -1.04443E-07 | 5.92133E-12 | 6.92071E-13 |
| 10 | 0.903262 | -4.21397E-05 | -3.83091E-08 | -1.7595E-11 | -3.99358E-12 |
| 12 | -9.33807 | 1.88814E-07 | 1.25533E-07 | -5.13665E-10 | -1.27776E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.1 | mm | 0.208 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 54.15 | mm | 0.217 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 50.27 | mm | 0.201 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.00, -2.99 and 1.01 dioptres
  in the three positions. The patent prints -1, -3 and +1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
