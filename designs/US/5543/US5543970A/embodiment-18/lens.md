# Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.33 to 1.63

- lens: US5543970A/embodiment-18
- source: US5543970A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.33 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 52.5 to 9.24 mm at f/2.33 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.33 | not given | 26.688 | 1.5 | 6 | 6 | 11.480268 |
| 2 | 20 | 1.63 | not given | 12.583 | 15.605 | 2.951 | 9.049 | 11.481885 |
| 3 | 9.24 | 1.63 | not given | 0.999 | 27.189 | 6.153 | 5.847 | 11.481373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.829 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 21.062 | 1.5 | air |  |
| 3 | 22.91 | 4.9 | 1.713 / 53.93 | element 2 |
| 4 | -188.79 | d4 | air |  |
| 5 | 72.383 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 13.85 | 2.5 | air |  |
| 7 | -16.936 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 21.644 | 2.3 | 1.84666 / 23.82 | element 5 |
| 9 | -137.829 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.531 | 4.5 | 1.7725 / 49.77 | element 6, asphere |
| 12 | -304.032 | 3.7 | air |  |
| 13 | -27.595 | 1.5 | 1.84666 / 23.82 | element 7 |
| 14 | 24.364 | 1.8 | air |  |
| 15 | 24.018 | 4.5 | 1.713 / 53.93 | element 8, asphere |
| 16 | -17.053 | d16 | air |  |
| 17 | infinity | 4 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.3956E-05 | -3.0386E-08 | -7.3196E-10 |
| 15 | 0 | -1.0319E-04 | 9.384E-08 | 1.5434E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
