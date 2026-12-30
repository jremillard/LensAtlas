# Zoom lens, 18 elements, 4.43 to 60.24 mm, f/1.63

- lens: US6985303B2/embodiment-2
- source: US6985303B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 60.24
- f_number: 1.63
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 18 elements with
spherical surfaces only. The focal length is 4.43 to 60.24 mm at f/1.63, with a half field of 35.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.63 | 35.8 | 1 | 50.39 | 2.59 | 3.231873 |
| 2 | 17.72 | 1.63 | not given | 22.01 | 22.35 | 9.62 | 3.246147 |
| 3 | 60.24 | 1.63 | not given | 30.82 | 3.1 | 20.06 | 3.236502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.06 | 1.22 | 1.84665 / 23.8 | element 1 |
| 2 | 48.22 | 6.07 | air |  |
| 3 | 127.48 | 5.99 | 1.72915 / 54.7 | element 2 |
| 4 | -114.07 | 0.1 | air |  |
| 5 | 40.88 | 7.62 | 1.73465 / 54.5 | element 3 |
| 6 | -527.12 | d6 | air |  |
| 7 | 72.63 | 0.8 | 1.8348 / 42.7 | element 4 |
| 8 | 14.6 | 2.77 | air |  |
| 9 | -1990.44 | 0.8 | 1.834 / 37.1 | element 5 |
| 10 | 49.26 | 2.87 | air |  |
| 11 | -14.98 | 0.8 | 1.80439 / 39.6 | element 6 |
| 12 | 21.99 | 4.29 | 1.84665 / 23.8 | element 7 |
| 13 | -34.13 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -281.18 | 2.53 | 1.67429 / 40.9 | element 8 |
| 16 | -28.66 | 0.1 | air |  |
| 17 | 35.18 | 4.73 | 1.59766 / 65 | element 9 |
| 18 | -18.87 | 0.8 | 1.84665 / 23.8 | element 10 |
| 19 | -38.85 | d19 | air |  |
| 20 | -22.2 | 0.8 | 1.79021 / 49 | element 11 |
| 21 | 9.6 | 4.03 | 1.84665 / 23.8 | element 12 |
| 22 | 43.27 | 10.65 | air |  |
| 23 | -25.28 | 0.8 | 1.845 / 43.5 | element 13 |
| 24 | 21.83 | 5.4 | 1.51499 / 55.8 | element 14 |
| 25 | -19.58 | 1 | air |  |
| 26 | 29.7 | 4.99 | 1.497 / 81.5 | element 15 |
| 27 | -26.71 | 0.5 | air |  |
| 28 | -654.09 | 1 | 1.80609 / 33.3 | element 16 |
| 29 | 19.41 | 5.4 | 1.497 / 81.5 | element 17 |
| 30 | -28.79 | 0.1 | air |  |
| 31 | 37.81 | 2.87 | 1.72607 / 55.2 | element 18 |
| 32 | -220.36 | 5 | air |  |
| 33 | infinity | 21 | 1.70154 / 41.1 |  |
| 34 | infinity | 6.75 | 1.51633 / 64 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17.72 | mm | 0.0709 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 60.24 | mm | 0.241 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 3.23187),
  `bf_2` (calculated 3.24615), `bf_3` (calculated 3.2365). The patent means something else, or the
  number was misread.
