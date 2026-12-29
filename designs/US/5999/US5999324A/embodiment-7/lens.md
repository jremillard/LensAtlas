# Zoom lens, 14 elements, 6.9 to 41.6 mm, f/4.6 to 5.8

- lens: US5999324A/embodiment-7
- source: US5999324A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 41.6
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 14 elements and 3 aspheric surfaces. The focal
length is 6.9 to 41.6 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 4.6 | not given | 0.55 | 2.537 | 1.2 | 3.3 | 1.165464 |
| 2 | 16 | 5.5 | not given | 5.665 | 1.547 | 0.61 | 7.68 | 1.1618 |
| 3 | 41.6 | 5.8 | not given | 9.859 | 0.35 | 0.37 | 10.447 | 1.153908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.615 | 0.4 | 1.84666 / 23.82 | element 1 |
| 2 | 14.109 | 1.84 | 1.6172 / 54 | element 2 |
| 3 | -59.729 | 0.05 | air |  |
| 4 | 10.291 | 1.2 | 1.6228 / 56.88 | element 3 |
| 5 | 25.185 | d5 | air |  |
| 6 | 25.185 | 0.3 | 1.7545 / 51.57 | element 4, asphere |
| 7 | 2.603 | 1.1 | air |  |
| 8 | -12.769 | 0.24 | 1.7545 / 51.57 | element 5 |
| 9 | 9.194 | 0.04 | air |  |
| 10 | 4.737 | 1.05 | 1.8335 / 21 | element 6 |
| 11 | -163.921 | 0.4 | air |  |
| 12 | -5.633 | 0.25 | 1.6968 / 56.47 | element 7 |
| 13 | 73.561 | d13 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | 5.23 | 1.7 | 1.51823 / 58.96 | element 8 |
| 16 | -20.825 | 0.05 | air |  |
| 17 | 5.598 | 1.85 | 1.51742 / 52.15 | element 9 |
| 18 | -8.354 | 0.45 | air |  |
| 19 | -4.499 | 0.3 | 1.84666 / 23.82 | element 10 |
| 20 | 27.274 | d20 | air |  |
| 21 | 5.444 | 2.05 | 1.51742 / 52.15 | element 11 |
| 22 | -4.493 | 0.65 | air |  |
| 23 | -6.624 | 0.3 | 1.801 / 46.54 | element 12, asphere |
| 24 | 6.83 | 0.3 | air | asphere |
| 25 | 4.576 | 1.15 | 1.5927 / 35.45 | element 13 |
| 26 | 50.278 | d26 | air |  |
| 27 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 28 | infinity | 3.2 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.2 | element 14 |
| 30 | -15.385 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.4608E-04 | 1.5327E-04 | -4.9879E-05 | 6.1788E-06 | -2.7828E-07 |
| 23 | 0 | -5.935E-03 | 4.0581E-04 | -2.1348E-04 | 5.0637E-06 | 1.7793E-06 |
| 24 | 0 | 2.1671E-04 | 6.0883E-04 | -9.5912E-05 | -1.4691E-06 | 1.0474E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 41.6 | mm | 0.166 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
