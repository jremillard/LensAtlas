# Zoom lens, 5 elements, 4.40 to 13.20 mm, f/3.4 to 6.1

- lens: US7177096B2/embodiment-3
- source: US7177096B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.40 to 13.20
- f_number: 3.4 to 6.1
- half_field_deg: 35.9 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.40 to 13.20 mm at f/3.4 to 6.1, with a half field of 35.9
to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.40 | 3.4 | 35.9 | 7.88 | 5.4 | 1.051717 |
| 2 | 7.00 | 4.2 | 23 | 3.66 | 7.57 | 1.039556 |
| 3 | 13.20 | 6.1 | 12.4 | 0.3 | 12.74 | 1.005011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125 | 0.6 | 1.834 / 40.9 | element 1 |
| 2 | 3.352 | 1.26 | air |  |
| 3 | 12.151 | 1 | 1.84666 / 23.8 | element 2, asphere |
| 4 | -53.712 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.063 | 1.66 | 1.65 / 58.6 | element 3 |
| 7 | -8.125 | 1 | 1.834 / 36 | element 4 |
| 8 | 3.002 | 0.15 | air |  |
| 9 | 2.555 | 1.4 | 1.6935 / 53.2 | element 5, asphere |
| 10 | 10.328 | d10 | air | asphere |
| 11 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.0014832 | -8.5178e-05 | 1.4804e-05 |
| 4 | 0 | -0.00041895 | -9.4808e-05 |  |
| 9 | 0 | -0.0018419 | 0.00048973 | -0.0004 |
| 10 | 0 | 0.013482 | 0.0025918 | -0.0002 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.40 | mm | 0.0176 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13.20 | mm | 0.0528 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.06 | mm | 0.0108 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.06 | mm | 0.0266 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.06 | mm | 0.0715 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `f_3` (calculated 13.142). A
  change of 0.006 in one air space, about the rounding of the table, brings back 13.20, so nothing
  is misprinted.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
