# Zoom lens, 16 elements, 29 to 68 mm, f/2.8

- lens: US5568323A/embodiment-4
- source: US5568323A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 2.8
- half_field_deg: 37.7 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements
and one aspheric surface. The focal length is 29 to 68 mm at f/2.8, with a half field of 37.7 to
17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.8 | 37.7 | 46.14 | 2.07 | 15.33 | 39.751787 |
| 2 | 50 | 2.8 | 23.1 | 14.01 | 13.22 | 7.91 | 47.160729 |
| 3 | 68 | 2.8 | 17.3 | 2.99 | 22.45 | 1.9 | 53.169791 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 946.38 | 2.1 | 1.76182 / 26.5 | element 1 |
| 2 | -2025.124 | 0.2 | air |  |
| 3 | 214.692 | 2 | 1.7725 / 49.6 | element 2 |
| 4 | 31.143 | 0.13 | 1.5201 / 50.8 | element 3 |
| 5 | 28.252 | 9.9 | air | asphere |
| 6 | 372.981 | 2 | 1.72916 / 54.7 | element 4 |
| 7 | 56.775 | 0.2 | air |  |
| 8 | 44.072 | 5.1 | 1.84666 / 23.9 | element 5 |
| 9 | 109.751 | d9 | air |  |
| 10 | 885.049 | 6 | 1.7725 / 49.6 | element 6 |
| 11 | -37.012 | 1.5 | 1.68893 / 31.1 | element 7 |
| 12 | -221.807 | 0.2 | air |  |
| 13 | 37.338 | 1.7 | 1.80518 / 25.4 | element 8 |
| 14 | 23.961 | 8.1 | 1.48749 / 70.2 | element 9 |
| 15 | 131.953 | 0.7 | air |  |
| 16 | 44.859 | 4.8 | 1.7725 / 49.6 | element 10 |
| 17 | 349.468 | d17 | air |  |
| 18 | infinity | 1.53 | air | stop in the patent, stop |
| 19 | -3313.133 | 3.3 | 1.84666 / 23.9 | 18 in the patent, element 11 |
| 20 | -41.282 | 1.5 | 1.7432 / 49.3 | 19 in the patent, element 12 |
| 21 | 64.841 | 3.2 | air | 20 in the patent |
| 22 | -35.818 | 1.6 | 1.8061 / 40.9 | 21 in the patent, element 13 |
| 23 | -58.767 | d23 | air | 22 in the patent |
| 24 | -118.103 | 4.7 | 1.5924 / 68.3 | 23 in the patent, element 14 |
| 25 | -27.071 | 0.1 | air | 24 in the patent |
| 26 | 61.274 | 5 | 1.5924 / 68.3 | 25 in the patent, element 15 |
| 27 | -96.714 | 2.5 | air | 26 in the patent |
| 28 | -28.769 | 1.5 | 1.76182 / 26.5 | 27 in the patent, element 16 |
| 29 | -98.46 | d29 | air | 28 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.1 | 2.4797E-06 | 4.0385E-10 | 1.4228E-12 | -1.6641E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.76 | mm | 0.159 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.75 | mm | 0.159 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.75 | mm | 0.159 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 47.1607),
  `bf_3` (calculated 53.1698). The patent means something else, or the number was misread.
