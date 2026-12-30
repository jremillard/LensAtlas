# Zoom lens, 17 elements, 4.45 to 60.51 mm, f/1.66

- lens: US6985303B2/embodiment-1
- source: US6985303B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 60.51
- f_number: 1.66
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 4.45 to 60.51 mm at f/1.66, with a half field of 35.7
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 1.66 | 35.7 | 1 | 52.65 | 2.59 | 3.254665 |
| 2 | 17.8 | 1.66 | not given | 22.43 | 24.33 | 9.48 | 3.265247 |
| 3 | 60.51 | 1.66 | not given | 31.25 | 5.69 | 19.3 | 3.265059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.4 | 1.22 | 1.845 / 22.7 | element 1 |
| 2 | 46.04 | 5.45 | air |  |
| 3 | 56.92 | 7.8 | 1.70694 / 56.1 | element 2 |
| 4 | -154.78 | 0.1 | air |  |
| 5 | 43.78 | 5.92 | 1.79285 / 48.7 | element 3 |
| 6 | 212.72 | d6 | air |  |
| 7 | 52.52 | 0.8 | 1.845 / 43.5 | element 4 |
| 8 | 14.05 | 2.22 | air |  |
| 9 | 94.02 | 0.8 | 1.845 / 35.6 | element 5 |
| 10 | 25.92 | 2.74 | air |  |
| 11 | -15.78 | 1.94 | 1.8449 / 36.8 | element 6 |
| 12 | 11.73 | 10 | 1.82955 / 24.2 | element 7 |
| 13 | -51.3 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -357.8 | 5.43 | 1.69904 / 56.3 | element 8 |
| 16 | -14.38 | 0.8 | 1.84499 / 25 | element 9 |
| 17 | -25.15 | 0.1 | air |  |
| 18 | 38.46 | 2.99 | 1.80879 / 47.1 | element 10 |
| 19 | -5893.54 | d19 | air |  |
| 20 | -29.39 | 0.8 | 1.84408 / 43.6 | element 11 |
| 21 | 11.14 | 5.21 | 1.84499 / 22.7 | element 12 |
| 22 | 130.82 | 8.66 | air |  |
| 23 | -496.01 | 1 | 1.84499 / 43.5 | element 13 |
| 24 | 32.87 | 1.48 | air |  |
| 25 | 23.83 | 4.87 | 1.49 / 56.9 | element 14 |
| 26 | -32.35 | 0.1 | air |  |
| 27 | 151.67 | 1 | 1.84499 / 24.7 | element 15 |
| 28 | 16.6 | 5.61 | 1.49005 / 71.7 | element 16 |
| 29 | -28.17 | 0 | air |  |
| 30 | 41.88 | 3.67 | 1.58174 / 67.4 | element 17 |
| 31 | -45.78 | 5 | air |  |
| 32 | infinity | 21 | 1.70154 / 41.1 |  |
| 33 | infinity | 6.75 | 1.51633 / 64 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 60.51 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 3.25466),
  `bf_2` (calculated 3.26525), `bf_3` (calculated 3.26506). The patent means something else, or the
  number was misread.
