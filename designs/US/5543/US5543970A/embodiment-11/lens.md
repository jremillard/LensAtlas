# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63

- lens: US5543970A/embodiment-11
- source: US5543970A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.22 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.22 to 1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.22 | not given | 29.787 | 1.4 | 5.5 | 6 | 5 | 8.464394 |
| 2 | 23 | 1.63 | not given | 16.964 | 14.223 | 1.627 | 6.3 | 8.573 | 8.467013 |
| 3 | 9.25 | 1.63 | not given | 2 | 29.186 | 4.72 | 6.3 | 5.48 | 8.467419 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.747 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.389 | 1.4 | air |  |
| 3 | 21.788 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | 2907.315 | d4 | air |  |
| 5 | -76.763 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.645 | 3.7 | air |  |
| 7 | 66.615 | 1.9 | 1.84666 / 23.82 | element 4 |
| 8 | -104.588 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 19.372 | 4.4 | 1.7725 / 49.77 | element 5 |
| 11 | -47.816 | d11 | air | asphere |
| 12 | -32.457 | 1.3 | 1.84666 / 23.82 | element 6 |
| 13 | 16.739 | 1.6 | air | asphere |
| 14 | 21.89 | 5 | 1.713 / 53.93 | element 7 |
| 15 | -15.813 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.0808E-04 | 1.0462E-08 | -1.9798E-08 |
| 11 | 0 | 3.3515E-05 | -1.0359E-08 | 1.8918E-10 |
| 13 | 0 | 7.2402E-05 | -3.5959E-08 | -1.9113E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
