# Zoom lens, 9 elements, 105 to 135 mm, f/2.8 to 3.6

- lens: US5734510A/embodiment-2
- source: US5734510A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements
with spherical surfaces only. The focal length is 105 to 135 mm at f/2.8 to 3.6, with a half field
of 9.1 to 11.6 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 105 | 2.8 | 9.1 | 5.5 | 19.71 | 38.393074 |
| 2 | 135 | 3.6 | 11.6 | 11.81 | 1.82 | 80.795073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.316 | 3.5 | 1.7859 / 44.2 | element 1 |
| 2 | 891.631 | 9.2 | air |  |
| 3 | 34.846 | 4.1 | 1.834 / 37.2 | element 2 |
| 4 | 92.863 | 1.16 | air |  |
| 5 | 253.905 | 1.5 | 1.80518 / 25.4 | element 3 |
| 6 | 30.768 | d6 | air |  |
| 7 | infinity | 5 | air | stop in the patent, stop |
| 8 | -24.463 | 1.8 | 1.68893 / 31.1 | 7 in the patent, element 4 |
| 9 | -100.263 | 6.62 | 1.744 / 44.8 | 8 in the patent, element 5 |
| 10 | -31.189 | 0.15 | air | 9 in the patent |
| 11 | 256.752 | 4.3 | 1.72 / 42 | 10 in the patent, element 6 |
| 12 | -68.812 | d12 | air | 11 in the patent |
| 13 | 203.49 | 3.24 | 1.7552 / 27.5 | 12 in the patent, element 7 |
| 14 | -84.468 | 5.38 | air | 13 in the patent |
| 15 | -64.514 | 1.5 | 1.883 / 40.8 | 14 in the patent, element 8 |
| 16 | 38.903 | 6.22 | air | 15 in the patent |
| 17 | 40.236 | 3.8 | 1.51633 / 64.1 | 16 in the patent, element 9 |
| 18 | 663.651 | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.42 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 9.1 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.82 | mm | 0.323 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 16.8969). The
  patent means something else, or the number was misread.
