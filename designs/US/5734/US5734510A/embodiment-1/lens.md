# Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6

- lens: US5734510A/embodiment-1
- source: US5734510A
- example: Embodiment 1, in text.md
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

| position | focal length | F-number | half field (deg) | d12 | d19 |
|---|---|---|---|---|---|
| 1 | 105 | 2.8 | 9.1 | 18.5 | 39.568934 |
| 2 | 135 | 3.6 | 11.6 | 1.2 | 87.590748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.994 | 3.9 | 1.7725 / 49.6 | element 1 |
| 2 | -281.792 | 7.18 | air |  |
| 3 | 32.782 | 3.17 | 1.834 / 37.2 | element 2 |
| 4 | 58.958 | 4.24 | air |  |
| 5 | 754.691 | 1.5 | 1.80518 / 25.4 | element 3 |
| 6 | 29.873 | 9.49 | air |  |
| 7 | -22.532 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | -49.21 | 8.11 | 1.7725 / 49.6 | element 5 |
| 9 | -30.769 | 0.15 | air |  |
| 10 | 163.697 | 4.15 | 1.734 / 51.5 | element 6 |
| 11 | -63.53 | 1 | air |  |
| 12 | infinity | d12 | air | stop in the patent, stop |
| 13 | 297.899 | 2.66 | 1.74077 / 27.8 | 12 in the patent, element 7 |
| 14 | -109.67 | 0.28 | air | 13 in the patent |
| 15 | -389.226 | 1.5 | 1.883 / 40.8 | 14 in the patent, element 8 |
| 16 | 21.123 | 4.5 | 1.5927 / 35.3 | 15 in the patent, element 9 |
| 17 | 72.214 | 8.38 | air | 16 in the patent |
| 18 | 30.786 | 3 | 1.51633 / 64.1 | 17 in the patent, element 10 |
| 19 | 45.179 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.6 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 9.1 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 87.64 | mm | 0.351 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 16.9409). The
  patent means something else, or the number was misread.
