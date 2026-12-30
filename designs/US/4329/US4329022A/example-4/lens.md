# Zoom lens, 10 elements, 100 to 198 mm, f/3.5

- lens: US4329022A/example-4
- source: US4329022A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 198
- f_number: 3.5
- half_field_deg: 42 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Two group type zoom lens with wide image
angle". It has 10 elements with spherical surfaces only. The focal length is 100 to 198 mm at f/3.5,
with a half field of 42 to 23.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 42 | 117.3 | 142.219816 |
| 2 | 140 | 3.5 | not given | 50.48 | 176.744309 |
| 3 | 198 | 3.5 | 23.5 | 4.07 | 224.126388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 611.5508 | 19.03 | 1.6668 / 33 | element 1 |
| 2 | -3225.81 | 0.37 | air |  |
| 3 | 685.484 | 8.57 | 1.72342 / 38 | element 2 |
| 4 | 83.8133 | 51.13 | air |  |
| 5 | 16791.25 | 14.9 | 1.60323 / 42.3 | element 3 |
| 6 | -233.2258 | 1.13 | air |  |
| 7 | -255.605 | 6.69 | 1.7725 / 49.6 | element 4 |
| 8 | 148.456 | 4.03 | air |  |
| 9 | 127.806 | 19.56 | 1.6727 / 32.1 | element 5 |
| 10 | -4849.38 | d10 | air |  |
| 11 | 195.685 | 11.98 | 1.63854 / 55.4 | element 6 |
| 12 | -728.024 | 7.71 | air |  |
| 13 | 98.956 | 15.43 | 1.51633 / 64.1 | element 7 |
| 14 | 348.297 | 0.39 | air |  |
| 15 | 94.968 | 20.16 | 1.51633 / 64.1 | element 8 |
| 16 | 189.552 | 7.02 | air |  |
| 17 | -866.323 | 15.1 | 1.80518 / 25.4 | element 9 |
| 18 | 69.419 | 9.07 | air |  |
| 19 | 193.996 | 21.37 | 1.60323 / 42.3 | element 10 |
| 20 | -139.032 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 198 | mm | 0.792 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 141.173). The
  patent means something else, or the number was misread.
