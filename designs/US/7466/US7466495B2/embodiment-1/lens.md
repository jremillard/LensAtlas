# Zoom lens, 8 elements, 6.53 to 18.22 mm, f/3.58 to 5.6

- lens: US7466495B2/embodiment-1
- source: US7466495B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 18.22
- f_number: 3.58 to 5.6
- half_field_deg: 30.03 to 10.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Image pickup apparatus and zoom lens". It has 8
elements and 6 aspheric surfaces. The focal length is 6.53 to 18.22 mm at f/3.58 to 5.6, with a half
field of 30.03 to 10.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.53 | 3.58 | 30.03 | 0.5 | 4.878 | 9.837 | 3.073 |
| 2 | 10.91 | 4.24 | 18.02 | 3.408 | 1.976 | 6.533 | 6.371 |
| 3 | 18.22 | 5.6 | 10.84 | 4.729 | 0.635 | 2.297 | 10.627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.615 | 0.6 | 1.834 / 37.34 | element 1 |
| 2 | 6.878 | 1.7 | air |  |
| 3 | infinity | 3.5 | 1.834 / 37.34 |  |
| 4 | infinity | 3.5 | 1.834 / 37.34 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 20.631 | 2 | 1.76802 / 49.24 | element 2, asphere |
| 7 | -11.95 | d7 | air | asphere |
| 8 | -22.339 | 0.4 | 1.5247 / 56.24 | element 3 |
| 9 | 49.436 | 0.5 | air | asphere |
| 10 | -9.832 | 0.4 | 1.78864 / 39.58 | element 4 |
| 11 | 11.596 | d11 | air |  |
| 12 | 12.38 | 1.5 | 1.58313 / 59.46 | element 5, asphere |
| 13 | -18.873 | 0.1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 10.506 | 1.646 | 1.5247 / 56.24 | element 6, asphere |
| 16 | -13.545 | d16 | air |  |
| 17 | 17.434 | 0.7 | 1.92286 / 20.88 | element 7 |
| 18 | 6.195 | 1.5 | air |  |
| 19 | 13.522 | 1.5 | 1.5247 / 56.24 | element 8 |
| 20 | -45.934 | 9.879 | air |  |
| 21 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.9596E-05 | -9.9683E-06 | 5.0547E-07 | -3.7287E-08 |
| 7 | 0 | 1.2157E-04 | -8.5842E-06 | 2.2163E-07 | -2.4349E-08 |
| 9 | 0 | -1.4E-03 | 8.7387E-05 | -1.8237E-05 | 1.4141E-06 |
| 12 | 0 | -3.7302E-05 | 1.3268E-04 | -1.4089E-05 | 8.5456E-07 |
| 13 | 0 | 4.124E-04 | 1.0581E-04 | -7.9961E-06 | 4.8027E-07 |
| 15 | 0 | -3.0719E-04 | 1.0178E-06 | 1.7193E-07 | -2.2714E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 10.91 | mm | 0.0436 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 18.22 | mm | 0.0729 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07466495-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.538785), `bf_2`
  (calculated 0.698088), `bf_3` (calculated 0.730859). A number in the table or the printed value
  may be misprinted, or it is rounded differently.
