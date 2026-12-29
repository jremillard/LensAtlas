# Zoom lens, 10 elements, 39 to 107 mm, f/4.1 to 8

- lens: US5493447A/embodiment-3
- source: US5493447A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4.1 to 8
- half_field_deg: 29 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4.1 to 8, with a half field of 29 to
11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 29 | 3.0502 | 5.1544 | 13.6952 | 7.389944 |
| 2 | 69.6 | 6 | 16.9 | 12.327 | 3.4619 | 6.1109 | 25.942363 |
| 3 | 107 | 8 | 11.3 | 18.1566 | 1.9829 | 1.7602 | 46.985085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.7089 | 1.3 | 1.80518 / 25.35 | element 1 |
| 2 | 17.2905 | 3 | 1.62041 / 60.14 | element 2 |
| 3 | 60.0753 | d3 | air |  |
| 4 | -22.3825 | 1 | 1.78797 / 49.45 | element 3 |
| 5 | 17.1966 | 2.5 | 1.75692 / 31.62 | element 4 |
| 6 | -61.4441 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 962.3482 | 2 | 1.62041 / 60.14 | element 5 |
| 9 | -42.4347 | 0.1 | air |  |
| 10 | 44.7533 | 3 | 1.5186 / 69.98 | element 6 |
| 11 | -11.0879 | 1 | 1.78472 / 25.8 | element 7 |
| 12 | -18.6202 | d12 | air |  |
| 13 | -34.0671 | 2.6 | 1.78472 / 25.8 | element 8 |
| 14 | -17.1462 | 1.3 | air |  |
| 15 | -17.9753 | 1.3 | 1.713 / 53.93 | element 9 |
| 16 | -112.1175 | 4 | air |  |
| 17 | -16 | 1.2 | 1.713 / 53.93 | element 10 |
| 18 | -57.7215 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.3897 | mm | 0.0296 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 69.6 | mm | 0.278 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.9418 | mm | 0.104 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.7306 | mm | 0.187 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 46.9851). The
  patent means something else, or the number was misread.
