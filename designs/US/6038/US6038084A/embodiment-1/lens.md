# Zoom lens, 11 elements, 4.1 to 39 mm, f/1.5 to 4.5

- lens: US6038084A/embodiment-1
- source: US6038084A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 39
- f_number: 1.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 5
aspheric surfaces. The focal length is 4.1 to 39 mm at f/1.5 to 4.5. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 | d24 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.5 | not given | 36.27 | 1.584 | 3.516 | 1.008515 |
| 2 | 12.6 | 2 | not given | 9.668 | 13.825 | 2.553 | 1.082946 |
| 3 | 39 | 4.5 | not given | 0.5 | 40.37 | 0.5 | 1.761854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.084 | 1 | 1.74957 / 51.74 | element 1, asphere |
| 2 | 12.301 | 0.01 | air |  |
| 3 | 12.099 | 0.632 | 1.85 / 40.04 | element 2 |
| 4 | 9.647 | 6.635 | air |  |
| 5 | -62.98 | 0.6 | 1.48749 / 70.44 | element 3 |
| 6 | 13.723 | 0.332 | air | asphere |
| 7 | 19.737 | 2 | 1.7885 / 22.6 | element 4 |
| 8 | 66.966 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 16.018 | 1.937 | 1.71751 / 52.9 | element 5, asphere |
| 11 | -60.272 | 0.1 | air |  |
| 12 | 9.743 | 2.482 | 1.7545 / 51.57 | element 6 |
| 13 | 191.786 | 0.1 | air |  |
| 14 | 71.489 | 1.383 | 1.83741 / 25.48 | element 7 |
| 15 | 6.912 | 1.711 | air |  |
| 16 | 61.956 | 0.692 | 1.82329 / 42.47 | element 8 |
| 17 | -598.634 | 0.082 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -8.823 | 0.6 | 1.59304 / 35.81 | element 9, asphere |
| 20 | 16.377 | 0.1 | air |  |
| 21 | 13.86 | 0.634 | 1.7985 / 22.6 | element 10 |
| 22 | 15.197 | 0.098 | air |  |
| 23 | 15.491 | 3.101 | 1.7545 / 51.57 | element 11 |
| 24 | -6.688 | d24 | air | asphere |
| 25 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.1906E-05 | 3.194E-07 | 1.0803E-10 | -1.4076E-11 | 6.0568E-14 |
| 6 | 0 | -1.9148E-04 | 8.4012E-07 | -7.6785E-09 | 0 | 0 |
| 10 | 0 | -6.325E-05 | -6.2077E-08 | 6.8251E-10 | -3.2807E-11 | -1.053E-13 |
| 19 | 0 | -6.7047E-04 | -3.1691E-05 | 2.4135E-06 | -4.4738E-08 | 6.094E-10 |
| 24 | 0 | 5.0458E-04 | -7.6708E-07 | 3.7831E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 36.9185). The
  patent prints spaces for this position that do not give them.
- Asphere: the patent prints the coefficients of surface 6 twice. The first list repeats A8 to A12
  of surface 1. The second one is used.
