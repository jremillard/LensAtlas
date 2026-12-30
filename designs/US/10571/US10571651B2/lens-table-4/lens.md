# Lens with several focus positions, 13 elements, 51.4 to 50.98 mm, f/2.96 to 5.4

- lens: US10571651B2/lens-table-4
- source: US10571651B2
- example: Lens table 4, in text.md
- type: lens with several focus positions
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.4 to 50.98
- f_number: 2.96 to 5.4
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Image pickup optical
system, image pickup apparatus having the image pickup optical system, lens apparatus having the
image pickup optical system, and image pickup system having the image pickup optical system". It has
13 elements with spherical surfaces only. The focal length is 51.4 to 50.98 mm at f/2.96 to 5.4,
with a half field of 33.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 51.4 | 2.96 | 33.2 | 7.61 | 55.970844 |
| 2 | 50.98 | 5.4 | 33.2 | 2.62 | 56.073186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.429 | 4 | 1.48749 / 70.2 | element 1 |
| 2 | 220.105 | 5 | air |  |
| 3 | 66.423 | 2.6 | 1.5927 / 35.3 | element 2 |
| 4 | 24.969 | 13.68 | air |  |
| 5 | -121.868 | 2.2 | 1.5927 / 35.3 | element 3 |
| 6 | 42.161 | 7.58 | air |  |
| 7 | 49.133 | 9.35 | 1.74951 / 35.3 | element 4 |
| 8 | -132.218 | 1.01 | air |  |
| 9 | 79.739 | 2 | 1.65412 / 39.7 | element 5 |
| 10 | 32.861 | 5.58 | air |  |
| 11 | 37.052 | 5 | 1.85478 / 24.8 | element 6 |
| 12 | 104.972 | d12 | air |  |
| 13 | 69.664 | 8.4 | 1.497 / 81.5 | element 7 |
| 14 | -27.999 | 1.9 | 1.8 / 29.8 | element 8 |
| 15 | -43.373 | 0.2 | air |  |
| 16 | 39.997 | 7.2 | 1.618 / 63.4 | element 9 |
| 17 | -39.997 | 1.3 | 1.65412 / 39.7 | element 10 |
| 18 | 31.106 | 4.44 | air |  |
| 19 | infinity | 6.53 | air | stop |
| 20 | -23.504 | 1.2 | 1.95375 / 32.3 | element 11 |
| 21 | 69.428 | 5.5 | 1.497 / 81.5 | element 12 |
| 22 | -23.68 | 0.4 | air |  |
| 23 | 678.216 | 4.3 | 2.001 / 29.1 | element 13 |
| 24 | -53.182 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.4 | mm | 0.206 | printed | lens table of Lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.95 | mm | 0.224 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 50.98 | mm | 0.204 | printed | lens table of Lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 112.14 | mm | 0.449 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 56.0732). The
  patent means something else, or the number was misread.
