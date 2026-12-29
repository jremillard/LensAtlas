# Zoom lens, 10 elements, 38.807 to 110.54 mm, f/4.1 to 8.2

- lens: US5666229A/embodiment-18
- source: US5666229A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.807 to 110.54
- f_number: 4.1 to 8.2
- half_field_deg: 29.3 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.807 to 110.54 mm at f/4.1 to 8.2, with
a half field of 29.3 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8067 | 4.1 | 29.3 | 2.1349 | 4.0186 | 3.0139 | 15.6978 | 9.367093 |
| 2 | 110.5402 | 8.2 | 10.8 | 16.3256 | 1.507 | 5.5256 | 1.5071 | 52.18304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.1529 | 3.767 | 1.5186 / 69.98 | element 1 |
| 2 | -42.3759 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -74.51 | d3 | air |  |
| 4 | -20.8372 | 1.256 | 1.77279 / 49.45 | element 3 |
| 5 | 22.4232 | 1.256 | air |  |
| 6 | 21.2435 | 1.884 | 1.86074 / 23.01 | element 4 |
| 7 | 72.018 | d7 | air |  |
| 8 | 177.2496 | 1.758 | 1.5186 / 69.98 | element 5 |
| 9 | -24.1704 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 36.178 | 3.516 | 1.5168 / 64.1 | element 6 |
| 12 | -11.4427 | 1.256 | 1.80518 / 25.35 | element 7 |
| 13 | -21.5337 | d13 | air |  |
| 14 | -315.6313 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -30.6587 | 0.782 | air |  |
| 16 | -86.566 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | 120.3806 | 4.867 | air |  |
| 18 | -15.5225 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -185.4644 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8067 | mm | 0.155 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 110.5402 | mm | 0.442 | printed | lens table of Embodiment 18 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3281 | mm | 0.0373 | printed | lens table of Embodiment 18 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.984 | mm | 0.212 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.36709). The
  patent means something else, or the number was misread.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.36709),
  `bf_2` (calculated 52.183). The other printed values fit.
