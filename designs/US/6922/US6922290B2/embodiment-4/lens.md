# Zoom lens, 7 elements, 39 to 140 mm, f/5.6 to 13.4

- lens: US6922290B2/embodiment-4
- source: US6922290B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 140
- f_number: 5.6 to 13.4
- half_field_deg: 28.5 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 7 elements and one
aspheric surface. The focal length is 39 to 140 mm at f/5.6 to 13.4, with a half field of 28.5 to
8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.5 | 14.59 | 8.403541 |
| 2 | 70 | 8 | 17 | 7.3 | 34.10209 |
| 3 | 140 | 13.4 | 8.8 | 2.88 | 90.10542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.248 | 2.3 | 1.50426 / 58.9 | element 1 |
| 2 | 245.934 | 1.25 | air |  |
| 3 | -18.051 | 3 | 1.84228 / 41.8 | element 2 |
| 4 | -131.296 | 1.99 | air |  |
| 5 | 316.65 | 2.8 | 1.48749 / 70.2 | element 3 |
| 6 | -17.951 | 2.11 | air |  |
| 7 | 53.992 | 3.26 | 1.51045 / 54.8 | element 4 |
| 8 | -11.389 | 1.1 | 1.83481 / 42.7 | element 5 |
| 9 | -19.153 | d9 | air |  |
| 10 | -50.141 | 2.53 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -29.358 | 5.11 | air |  |
| 12 | -10.287 | 1.4 | 1.69001 / 56.2 | element 7 |
| 13 | -56.443 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.327E-05 | 1.9368E-07 | 3.2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.44 | mm | 0.134 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.97 | mm | 0.36 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 70.8239),
  `bf_2` (calculated 34.1021). The patent prints spaces for this position that do not give them.
