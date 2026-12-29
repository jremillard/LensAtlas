# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/4.65 to 5.8

- lens: US5283693A/embodiment-12
- source: US5283693A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.65 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 3 aspheric surfaces. The focal length is 24.7 to 48.5 mm at f/4.65 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d6 | d13 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.65 | not given | 9.525 | 12.285 | 0 | 36.369652 |
| 2 | 34 | 5.3 | not given | 3.516 | 8.009 | 5.442 | 38.702244 |
| 3 | 48.5 | 5.8 | not given | 2 | 1.3 | 13.98 | 42.363413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.349 | 2.059 | 1.78831 / 47.32 | element 1 |
| 2 | 10.769 | 6.775 | air |  |
| 3 | 26.28 | 2.612 | 1.80518 / 25.43 | element 2 |
| 4 | 51.745 | 0.035 | 1.5179 / 52.31 | element 3 |
| 5 | 28.097 | d5 | air | asphere |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 2.2 | air | stop |
| 8 | 12.937 | 4.404 | 1.60311 / 60.74 | element 4 |
| 9 | -91.204 | 3.712 | air |  |
| 10 | -21.47 | 2.11 | 1.84666 / 23.82 | element 5, asphere |
| 11 | 858.222 | 2.563 | air | asphere |
| 12 | -68.446 | 2.548 | 1.77551 / 37.9 | element 6 |
| 13 | -24.982 | d13 | air |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.062E-04 | 6.6908E-06 | -1.5344E-05 | 1.2536E-07 | 4.5048E-07 | -5.8343E-08 | -7.5656E-10 |
| 10 | 0 | 0 | 1.9377E-04 | 0 | -1.4866E-06 | 0 | -3.2963E-08 | 0 |
| 11 | 0 | 0 | 2.7738E-04 | 0 | -1.421E-06 | 0 | 2.506E-08 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | 1.3705E-10 | 4.5626E-11 | -3.4805E-12 |
| 10 | 1.0987E-09 | 0 | -9.1364E-12 |
| 11 | -5.2535E-10 | 0 | 6.9918E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.5 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 14 is a plane in air behind the lens. The patent does not explain it; probably it is a
  flare stop.
