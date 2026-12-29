# Zoom lens, 7 elements, 39 to 116 mm, f/4.9 to 11.5

- lens: US6236518B1/embodiment-1
- source: US6236518B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 116
- f_number: 4.9 to 11.5
- half_field_deg: 28.5 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and one aspheric surface. The focal length is 39 to 116 mm at f/4.9 to 11.5, with a half
field of 28.5 to 10.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 39 | 4.9 | 28.5 | 11.4 | 9.496637 |
| 2 | 60 | 6.1 | 19.4 | 6.44 | 25.94476 |
| 3 | 116 | 11.5 | 10.5 | 2 | 69.84751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.22 | 2.3 | 1.48498 / 65.5 | element 1 |
| 2 | -577.678 | 1.06 | air |  |
| 3 | -15.715 | 1.5 | 1.847 / 35.1 | element 2 |
| 4 | -38.27 | 3.77 | air |  |
| 5 | 594.793 | 2.62 | 1.48 / 67.2 | element 3 |
| 6 | -15.449 | 0.1 | air |  |
| 7 | 193.244 | 3.26 | 1.51968 / 52 | element 4 |
| 8 | -10.385 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | -19.977 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -101.408 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -37.555 | 4.85 | air | 11 in the patent |
| 13 | -10.106 | 1.4 | 1.74566 / 51.4 | 12 in the patent, element 7 |
| 14 | -59.033 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 7.247E-05 | 3.573E-07 | 3.002E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 116 | mm | 0.464 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.46 | mm | 0.0378 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.84 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.51 | mm | 0.278 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 116.5), `bf_2`
  (calculated 25.9448), `bf_3` (calculated 69.8475). The printed spaces are rounded, and the values
  change quickly with them.
