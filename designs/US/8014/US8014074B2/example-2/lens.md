# Viewfinder, 4 elements, 52.09 to 50.27 mm

- lens: US8014074B2/example-2
- source: US8014074B2
- example: Example 2, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.09 to 50.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 52.09 to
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
| 1 | 52.09 | not given | not given | 2.72 | 1.66 |
| 2 | 53.94 | not given | not given | 0.7 | 4 |
| 3 | 50.27 | not given | not given | 4.68 | 0.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 83.25 | 1.51633 / 64.1 |  |
| 5 | infinity | 0.51 | air |  |
| 6 | -1074.933 | 1.75 | 1.58306 / 30.2 | element 1 |
| 7 | 58.939 | d7 | air | asphere |
| 8 | 27.128 | 4.67 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -98.388 | d9 | air |  |
| 10 | 19.469 | 5 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -77.618 | 3.67 | air |  |
| 12 | -98.169 | 2.01 | 1.60342 / 38 | element 4 |
| 13 | 15.832 | 22 | air |  |
| 14 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2.79002 | 4.38192E-06 | -1.98995E-08 | -2.54909E-10 | 1.13055E-12 |
| 8 | -0.794546 | 1.98507E-05 | -1.01573E-07 | 5.32702E-12 | 6.8269E-13 |
| 10 | 0.90022 | -4.2188E-05 | -3.52646E-08 | 3.6826E-11 | -4.07149E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.09 | mm | 0.208 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.94 | mm | 0.216 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 50.27 | mm | 0.201 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.01, -3.01 and 0.99 dioptres
  in the three positions. The patent prints -1, -3 and +1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
