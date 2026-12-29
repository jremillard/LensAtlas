# Zoom lens, 5 elements, 39 to 102 mm, f/4.3 to 11.2

- lens: US5687028A/embodiment-3
- source: US5687028A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4.3 to 11.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 39 to 102 mm at f/4.3 to 11.2, with a half
field of 28.4 to 12 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 4.3 | 28.4 | 13.06 | 11.2805 |
| 2 | 55 | 6.1 | 21.2 | 8.43 | 25.74331 |
| 3 | 102 | 11.2 | 12 | 3.22 | 68.316066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.45 | 1.4 | 1.76182 / 26.6 | element 1 |
| 2 | -39.828 | 0.5 | air |  |
| 3 | 38.19 | 2 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 26.519 | 3.27 | air |  |
| 5 | 46.496 | 5.3 | 1.48749 / 70.2 | element 3 |
| 6 | -12.364 | 2 | air |  |
| 7 | infinity | d7 | air | stop in the patent, stop |
| 8 | -41.068 | 3 | 1.58547 / 29.9 | 7 in the patent, element 4, asphere |
| 9 | -18.468 | 3.33 | air | 8 in the patent |
| 10 | -10.129 | 1.4 | 1.83481 / 42.7 | 9 in the patent, element 5 |
| 11 | -44.165 | d11 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.1454E-04 | -1.1994E-06 | 0 |
| 8 | 0 | 6.5421E-05 | -3.2866E-07 | 4.3405E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.28 | mm | 0.0371 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.76 | mm | 0.095 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.29 | mm | 0.265 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 11.2805),
  `bf_2` (calculated 25.7433), `bf_3` (calculated 68.3161). The printed back focus is 2 mm too short
  in all embodiments of this patent.
