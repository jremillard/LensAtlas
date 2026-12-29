# Zoom lens, 12 elements, 29 to 101.28 mm, f/3.6 to 4.7

- lens: US6487023B2/embodiment-2
- source: US6487023B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.28
- f_number: 3.6 to 4.7
- half_field_deg: 38 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system and a zoom lens
barrel therefor". It has 12 elements and one aspheric surface. The focal length is 29 to 101.28 mm
at f/3.6 to 4.7, with a half field of 38 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38 | 2.17 | 11.31 | 5.97 | 39.49333 |
| 2 | 50 | 4.2 | 23 | 13.72 | 6.22 | 2.99 | 51.528348 |
| 3 | 101.28 | 4.7 | 11.7 | 29.34 | 1.23 | 1.12 | 63.800742 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.068 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 73.44 | 6.24 | 1.60311 / 60.7 | element 2 |
| 3 | -433.656 | 0.1 | air |  |
| 4 | 39.851 | 5.24 | 1.6968 / 55.5 | element 3 |
| 5 | 89.403 | d5 | air |  |
| 6 | 69.608 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 13.032 | 5.13 | air |  |
| 8 | -27.206 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 158.134 | 0.1 | air |  |
| 10 | 29.311 | 4.44 | 1.78472 / 25.7 | element 6 |
| 11 | -26.184 | 0.31 | air |  |
| 12 | -22.684 | 1.3 | 1.804 / 46.6 | element 7 |
| 13 | 244.295 | d13 | air |  |
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 43.881 | 3.5 | 1.51633 / 64.1 | 14 in the patent, element 8 |
| 16 | -43.881 | 0.1 | air | 15 in the patent |
| 17 | 24.503 | 3.67 | 1.6228 / 57 | 16 in the patent, element 9 |
| 18 | -175.614 | 1.11 | air | 17 in the patent |
| 19 | -33.785 | 1.5 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | 1708.459 | d20 | air | 19 in the patent |
| 21 | 47.77 | 4.17 | 1.48749 / 70.2 | 20 in the patent, element 11 |
| 22 | -26.961 | 4.95 | air | 21 in the patent |
| 23 | -1000 | 2 | 1.6393 / 44.9 | 22 in the patent, element 12, asphere |
| 24 | 51.517 | d24 | air | 23 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | -1 | -4.473E-05 | -7.789E-08 | -4.705E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.5 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.49 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.28 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.08 | mm | 0.256 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 63.8007). The
  patent means something else, or the number was misread.
