# Zoom lens, 14 elements, 1 to 7.329 mm, f/1.6

- lens: US4618219A/example-3
- source: US4618219A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.329
- f_number: 1.6
- half_field_deg: 27.75 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.329 mm at f/1.6, with a half field of 27.75 to 4.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 27.75 | 0.113 | 3.321 | 0.446 | 0.446494 |
| 2 | 3.494 | 1.6 | not given | 2.362 | 0.665 | 0.853 | 0.446786 |
| 3 | 7.329 | 1.6 | 4.1 | 3.103 | 0.261 | 0.516 | 0.448969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.769 | 0.25 | 1.80518 / 25.4 | element 1 |
| 2 | 4.466 | 0.94 | 1.60311 / 60.7 | element 2 |
| 3 | -14.784 | 0.01 | air |  |
| 4 | 3.874 | 0.5 | 1.62299 / 58.2 | element 3 |
| 5 | 12.13 | d5 | air |  |
| 6 | 13.356 | 0.11 | 1.834 / 37.2 | element 4 |
| 7 | 1.459 | 0.45 | air |  |
| 8 | -1.694 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 1.913 | 0.31 | 1.84666 / 23.9 | element 6 |
| 10 | -11.46 | d10 | air |  |
| 11 | -2.419 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -17.528 | d12 | air |  |
| 13 | infinity | 0.16 | air | stop |
| 14 | 56.713 | 0.42 | 1.72 / 50.2 | element 8 |
| 15 | -2.467 | 0.11 | air |  |
| 16 | 4.226 | 0.45 | 1.60311 / 60.7 | element 9 |
| 17 | -4.521 | 0.09 | air |  |
| 18 | -2.879 | 0.12 | 1.84666 / 23.9 | element 10 |
| 19 | -12.569 | 0.01 | air |  |
| 20 | 1.583 | 0.59 | 1.49831 / 65 | element 11 |
| 21 | 13.471 | 1.28 | air |  |
| 22 | -2.218 | 0.1 | 1.834 / 37.2 | element 12 |
| 23 | 1.244 | 0.16 | air |  |
| 24 | 5.689 | 0.32 | 1.49831 / 65 | element 13 |
| 25 | -1.793 | 0.01 | air |  |
| 26 | 1.545 | 0.53 | 1.48749 / 70.1 | element 14 |
| 27 | -2.46 | 0.48 | air |  |
| 28 | infinity | 0.57 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.442 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.494 | mm | 0.014 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.442 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.329 | mm | 0.0293 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.442 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 0.448969). The
  patent means something else, or the number was misread.
