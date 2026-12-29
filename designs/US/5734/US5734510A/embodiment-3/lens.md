# Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6

- lens: US5734510A/embodiment-3
- source: US5734510A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 105 to 135
- f_number: 2.8 to 3.6
- half_field_deg: 9.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 105 to 135 mm at f/2.8 to 3.6, with a half field
of 9.1 to 11.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 |
|---|---|---|---|---|---|---|
| 1 | 105 | 2.8 | 9.1 | 12.79 | 18.97 | 38.969945 |
| 2 | 135 | 3.6 | 11.6 | 19.06 | 1.46 | 80.606528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.466 | 3.9 | 1.762 / 40.1 | element 1 |
| 2 | -1507.058 | 2.41 | air |  |
| 3 | 34.043 | 3.68 | 1.618 / 63.4 | element 2 |
| 4 | 74.998 | 1.57 | air |  |
| 5 | 276.982 | 1.5 | 1.7495 / 35.3 | element 3 |
| 6 | 29.91 | d6 | air |  |
| 7 | -25.49 | 1.8 | 1.71736 / 29.5 | element 4 |
| 8 | -189.152 | 9.64 | 1.804 / 46.6 | element 5 |
| 9 | -35.637 | 0.15 | air |  |
| 10 | 305.949 | 4.15 | 1.734 / 51.5 | element 6 |
| 11 | -68.878 | 1 | air |  |
| 12 | infinity | d12 | air | stop in the patent, stop |
| 13 | 285.56 | 2.99 | 1.801 / 35 | 12 in the patent, element 7 |
| 14 | -105.285 | 6.08 | air | 13 in the patent |
| 15 | -95.905 | 1.5 | 1.883 / 40.8 | 14 in the patent, element 8 |
| 16 | 24.233 | 3 | 1.5927 / 35.3 | 15 in the patent, element 9 |
| 17 | 70.244 | 6.75 | air | 16 in the patent |
| 18 | 39.358 | 3.2 | 1.60562 / 43.7 | 17 in the patent, element 10 |
| 19 | 85.498 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 9.1 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.68 | mm | 0.323 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 16.8837). The
  patent means something else, or the number was misread.
