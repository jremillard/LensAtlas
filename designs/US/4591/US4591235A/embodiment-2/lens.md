# Zoom lens, 15 elements, 28.8 to 82.5 mm, f/3.6 to 4.63

- lens: US4591235A/embodiment-2
- source: US4591235A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.63
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 28.8 to 82.5 mm at f/3.6 to 4.63, with a
half field of 38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38 | 46 | 3.7 | 13.73 | 43.792722 |
| 2 | 50 | 4 | not given | 16.08 | 9.33 | 8.1 | 49.407752 |
| 3 | 82.5 | 4.63 | not given | 1.2 | 16.73 | 0.7 | 56.824384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1.7 | 1.6968 / 55.4 | element 1 |
| 2 | 33.933 | 7 | air |  |
| 3 | 502.974 | 5.5 | 1.7106 / 43.3 | element 2 |
| 4 | -59.941 | 0.1 | air |  |
| 5 | -93.188 | 1.5 | 1.6968 / 55.4 | element 3 |
| 6 | 39.682 | 0.1 | air |  |
| 7 | 31.455 | 3.3 | 1.80518 / 25.4 | element 4 |
| 8 | 46.417 | d8 | air |  |
| 9 | 41.504 | 1 | 1.8075 / 35.5 | element 5 |
| 10 | 17.645 | 7 | 1.72 / 50.3 | element 6 |
| 11 | -30.307 | 1.5 | 1.80518 / 25.4 | element 7 |
| 12 | -88.826 | 0.15 | air |  |
| 13 | 31.188 | 3 | 1.64 / 60.2 | element 8 |
| 14 | 120.353 | d14 | air |  |
| 15 | -121.072 | 3.5 | 1.84666 / 23.9 | element 9 |
| 16 | -21.648 | 1.3 | 1.7725 / 49.8 | element 10 |
| 17 | 30.431 | 2 | air |  |
| 18 | -37.636 | 1 | 1.7725 / 49.8 | element 11 |
| 19 | -59.214 | d19 | air |  |
| 20 | -205.345 | 2.5 | 1.7725 / 49.8 | element 12 |
| 21 | -34.24 | 0.1 | air |  |
| 22 | 147.228 | 1.3 | 1.65446 / 33.9 | element 13 |
| 23 | 26.877 | 10 | 1.6583 / 58.5 | element 14 |
| 24 | -18.696 | 1.2 | 1.805 / 41 | element 15 |
| 25 | -118.697 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in or at the third lens group, which begins with surface 15.
- Field: the text gives about 76 degrees at the wide end for the lenses of this invention together.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 82.0049). The
  patent means something else, or the number was misread.
