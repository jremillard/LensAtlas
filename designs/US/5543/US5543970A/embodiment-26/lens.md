# Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2.17 to 1.85

- lens: US5543970A/embodiment-26
- source: US5543970A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.17 to 1.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.17 to 1.85. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.17 | not given | 30.982 | 1.4 | 9 | 5 | 14.757705 |
| 2 | 19 | 2.02 | not given | 14.726 | 17.656 | 4.977 | 9.023 | 14.760492 |
| 3 | 9.25 | 1.85 | not given | 2 | 30.382 | 7.05 | 6.95 | 14.760925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.526 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.795 | 1.4 | air |  |
| 3 | 22.329 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | 392.438 | d4 | air |  |
| 5 | -67.208 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.412 | 3.7 | air |  |
| 7 | 61.292 | 1.9 | 1.84666 / 23.82 | element 4 |
| 8 | -70.382 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 25.172 | 7.3 | 1.618 / 63.39 | element 5, asphere |
| 11 | -10.512 | 1.5 | 1.84666 / 23.92 | element 6 |
| 12 | -16.357 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.0026E-04 | -1.0307E-06 | -3.1344E-09 |
| 10 | 0 | -5.6905E-05 | 1.9832E-07 | -6.4948E-09 |
| 12 | 0 | 2.3776E-07 | 3.0464E-08 | -2.5016E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
