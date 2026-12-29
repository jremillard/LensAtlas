# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63

- lens: US5543970A/embodiment-14
- source: US5543970A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.21 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.21 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.21 | not given | 29.59 | 1.4 | 5.2 | 5 | 13.208986 |
| 2 | 19 | 1.63 | not given | 14.168 | 16.822 | 2.376 | 7.824 | 13.207266 |
| 3 | 9.25 | 1.63 | not given | 2 | 28.99 | 4.956 | 5.244 | 13.207002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.017 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 19.813 | 1.4 | air |  |
| 3 | 21.114 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | 345.71 | d4 | air |  |
| 5 | -90.577 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.401 | 3.7 | air |  |
| 7 | 55.633 | 1.9 | 1.84666 / 23.82 | element 4 |
| 8 | -138.775 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 55.351 | 3 | 1.713 / 53.93 | element 5 |
| 11 | -46.597 | 6.7 | air | asphere |
| 12 | 98.701 | 6.3 | 1.618 / 63.39 | element 6 |
| 13 | -10.393 | 1.3 | 1.84666 / 23.82 | element 7 |
| 14 | -17.8 | d14 | air | asphere |
| 15 | infinity | 5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.0644E-04 | -4.4401E-07 | -1.1411E-08 |
| 11 | 0 | 2.3136E-05 | 3.1636E-08 | -5.765E-10 |
| 14 | 0 | 7.1539E-07 | -2.0593E-08 | -4.4352E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
