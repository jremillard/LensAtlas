# Zoom lens, 18 elements, 24.7 to 100 mm, f/4.12 to 5.77

- lens: US7616385B2/example-4
- source: US7616385B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere, diffractive
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 100
- f_number: 4.12 to 5.77
- half_field_deg: 41.2 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and one aspheric surface. The focal length is 24.7 to 100 mm
at f/4.12 to 5.77, with a half field of 41.2 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 587.6
  nm, first order. A negative C2 focuses. C2 of the patent is the same number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d14 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 41.2 | 10.14 | 2.76 | 27.46 | 1.92 | 13.56 | 56.240591 |
| 2 | 77.06 | not given | not given | 3.67 | 37.32 | 8.39 | 11 | 3.61 | 66.846695 |
| 3 | 100 | 5.77 | 12.2 | 5.29 | 46.58 | 3.5 | 12.37 | 1.99 | 75.759515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.391 | 3.5 | 1.84666 / 23.9 | element 1 |
| 2 | 72.128 | d2 | air |  |
| 3 | 76.15 | 10.2 | 1.622992 / 58.2 | element 2 |
| 4 | 387.369 | 0.18 | air |  |
| 5 | 64.63 | 7.3 | 1.712995 / 53.9 | element 3 |
| 6 | 178.513 | d6 | air |  |
| 7 | 94.225 | 1.9 | 1.772499 / 49.6 | element 4 |
| 8 | 16.108 | 9.13 | air |  |
| 9 | -181.139 | 1.3 | 1.882997 / 40.8 | element 5 |
| 10 | 42.713 | 0.2 | air |  |
| 11 | 25.526 | 6.3 | 1.805181 / 25.4 | element 6 |
| 12 | -111.99 | 0.5 | air |  |
| 13 | -73.009 | 1.3 | 1.666718 / 48.3 | element 7 |
| 14 | 50.888 | d14 | air |  |
| 15 | infinity | 4.86 | air | stop |
| 16 | 113.251 | 1.2 | 1.712995 / 53.9 | element 8 |
| 17 | 26.489 | 4.4 | 1.48749 / 70.2 | element 9 |
| 18 | -44.341 | 0.2 | air |  |
| 19 | 32.653 | 5.5 | 1.48749 / 70.2 | element 10 |
| 20 | -18.337 | 1 | 1.688931 / 31.1 | element 11 |
| 21 | -30.856 | d21 | air |  |
| 22 | -64.763 | 3 | 1.805181 / 25.4 | element 12 |
| 23 | -21.09 | 1 | 1.743997 / 44.8 | element 13 |
| 24 | 121.61 | 7.08 | air |  |
| 25 | -38.363 | 1.8 | 1.603112 / 60.6 | element 14 |
| 26 | -90.966 | d26 | air |  |
| 27 | -303.487 | 7.2 | 1.570989 / 50.8 | element 15 |
| 28 | -32.726 | 0.2 | air | asphere |
| 29 | 274.537 | 7.9 | 1.496999 / 81.5 | element 16 |
| 30 | -26.51 | 3 | 1.63555 / 22.7 | element 17 |
| 31 | -20.376 | 1.8 | 1.84666 / 23.9 | element 18 |
| 32 | -51.294 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0.431517 | 1.67864E-06 | -1.71793E-09 | 8.15241E-12 | -3.72129E-14 |

Diffractive surface:

| surface | C2 |
|---|---|
| 2 | -1.60416E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The program had filed the coefficients of the diffractive surface as aspheric terms of another
  surface. With them on surface 2 the printed focal lengths and the image distance come out.
- Positions 2 and 3: the patent prints focal lengths of 77.06 and 100 mm, the printed spaces give
  71.62 and 101.9 mm. No single misprint explains it, so these two are not expected values. Position
  1 agrees.
