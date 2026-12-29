# Zoom lens, 10 elements, 5.06 to 17.4 mm, f/3.57 to 5.1

- lens: US7411741B2/example-1
- source: US7411741B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 17.4
- f_number: 3.57 to 5.1
- half_field_deg: 40.64 to 12.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system including reflective surface
which reflects optical path and image pickup apparatus including the system". It has 10 elements and
7 aspheric surfaces. The focal length is 5.06 to 17.4 mm at f/3.57 to 5.1. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.57 | 40.64 | 0.5 | 5.96 | 8.05 | 3 | 3.5 |
| 2 | 9.39 | 4.48 | 21.81 | 3.94 | 2.51 | 5.47 | 5.26 | 3.82 |
| 3 | 17.4 | 5.1 | 12.24 | 6.36 | 0.1 | 1.9 | 9.15 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.5 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 9.307 | 2.82 | air | asphere |
| 3 | infinity | 9 | 1.834 / 37.16 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.58 | 2.91 | 1.713 / 53.87 | element 2, asphere |
| 6 | -16.892 | d6 | air | asphere |
| 7 | -21.881 | 0.7 | 1.883 / 40.76 | element 3 |
| 8 | 15.332 | 1.15 | air |  |
| 9 | -12.701 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 14.117 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -22.374 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.306 | 2.21 | 1.60562 / 43.72 | element 6, asphere |
| 14 | -47.108 | 0.2 | air | asphere |
| 15 | 12.266 | 2.94 | 1.497 / 81.54 | element 7 |
| 16 | -14.421 | 0.1 | air |  |
| 17 | 14.842 | 2.14 | 1.48749 / 70.23 | element 8 |
| 18 | -17.807 | 0.82 | 1.92286 / 20.88 | element 9 |
| 19 | 4.864 | d19 | air |  |
| 20 | 9.403 | 2 | 1.497 / 81.54 | element 10, asphere |
| 21 | -87.995 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -9.62954E-05 | -9.91838E-07 | 4.4403E-09 | -1.56989E-10 |
| 5 | 0 | -8.95438E-05 | 5.36299E-07 | -4.29158E-08 | 1.58586E-09 |
| 6 | 0 | 6.15799E-05 | 1.51272E-06 | -7.64944E-08 | 2.20503E-09 |
| 13 | 0 | 7.75773E-05 | -4.26074E-06 | 1.19693E-06 | -1.19729E-08 |
| 14 | 0 | 6.3934E-04 | 8.68992E-08 | 1.27478E-06 | 0 |
| 20 | 0 | -2.91158E-04 | 0 | 0 | 0 |
| 21 | 0 | -5.22271E-04 | 4.57457E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 9.39 | mm | 0.0376 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39 | mm | 0.006 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39 | mm | 0.0087 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07411741-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.404368), `bf_2`
  (calculated 0.417021), `bf_3` (calculated 0.419684). A number in the table or the printed value
  may be misprinted, or it is rounded differently.
- Field: the plots of the patent are labelled up to these angles.
