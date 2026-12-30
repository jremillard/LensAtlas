# Viewfinder, 4 elements, 51.11 to 48.73 mm

- lens: US8014074B2/example-6
- source: US8014074B2
- example: Example 6, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.11 to 48.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Finder optical system and image pickup
apparatus using the same". It has 4 elements and 4 aspheric surfaces. The focal length is 51.11 to
48.73 mm. The table gives 3 positions.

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
| 1 | 51.11 | not given | not given | 2.56 | 2.14 |
| 2 | 54.08 | not given | not given | 0.7 | 4 |
| 3 | 48.73 | not given | not given | 4.19 | 0.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | infinity | 1 | 1.58306 / 30.2 |  |
| 3 | infinity | 3.3 | air |  |
| 4 | infinity | 83.8 | 1.65844 / 50.9 |  |
| 5 | infinity | 0.69 | air |  |
| 6 | -278.467 | 1.75 | 1.58306 / 30.2 | element 1 |
| 7 | 48.037 | d7 | air | asphere |
| 8 | 28.487 | 4.72 | 1.5247 / 56.2 | element 2, asphere |
| 9 | -115.198 | d9 | air |  |
| 10 | 18.138 | 5.25 | 1.5247 / 56.2 | element 3, asphere |
| 11 | -43.017 | 2.92 | air |  |
| 12 | -58.747 | 2.97 | 1.49171 / 57.4 | element 4, asphere |
| 13 | 13.398 | 22 | air |  |
| 14 | infinity |  | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.36602 | 8.23819E-07 | -1.7775E-07 | 6.76616E-10 | -1.56161E-12 |
| 8 | -1.26111 | 1.03583E-05 | -1.41272E-07 | 6.62637E-11 | 1.78319E-13 |
| 10 | 0.156975 | -2.45955E-05 | -4.59917E-08 | 2.9186E-10 | -2.25989E-12 |
| 12 | 11.6956 | 8.1584E-06 | -1.21407E-08 | 1.10325E-09 | -2.98027E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.11 | mm | 0.204 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 54.08 | mm | 0.216 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 48.73 | mm | 0.195 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the plane of surface 1 appears at -1.00, -3.18 and 1.06 dioptres
  in the three positions. The patent prints -1, -3 and +1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
