# Zoom lens, 10 elements, 32.801 to 83.008 mm, f/3.6 to 9.12

- lens: US5144489A/embodiment-12
- source: US5144489A
- example: Table 12 (Embodiment 12), in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.801 to 83.008
- f_number: 3.6 to 9.12
- half_field_deg: 32.35 to 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 32.801 to 83.008 mm at f/3.6 to 9.12, with a half
field of 32.35 to 14.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.62 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 32.8015 | 3.6 | 32.35 | 12.3786 | 4.984459 |
| 2 | 50.0033 | not given | not given | 6.207 | 20.848569 |
| 3 | 83.008 | 9.12 | 14.65 | 1.5278 | 51.278123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.667 | 3.3 | 1.65844 / 50.8 | element 1 |
| 2 | 45.566 | 2.6 | air |  |
| 3 | -29.557 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 14 | 8.6 | 1.58144 / 40.7 | element 3 |
| 5 | -46.563 | 0.6 | air |  |
| 6 | 32.361 | 1.8 | 1.744 / 45 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 3.6 | 1.54739 / 53.5 | element 5 |
| 9 | -10.957 | 1.7 | 1.86074 / 23 | element 6 |
| 10 | -17.338 | 3.24 | air |  |
| 11 | infinity | 1.2 | 1.86074 / 23 | element 7 |
| 12 | -112.757 | d12 | air |  |
| 13 | -34.637 | 3.9 | 1.67003 / 47.1 | element 8 |
| 14 | -13.537 | 1.5 | air |  |
| 15 | -12.91 | 1.2 | 1.80218 / 44.7 | element 9 |
| 16 | -37 | 3.5 | air |  |
| 17 | -14 | 1.3 | 1.59319 / 67.9 | element 10 |
| 18 | -73.452 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.8015 | mm | 0.131 | printed | lens table of Table 12 (Embodiment 12) in text.md |
| f_2 | focal length | position 2 | 50.0033 | mm | 0.2 | printed | lens table of Table 12 (Embodiment 12) in text.md |
| f_3 | focal length | position 3 | 83.008 | mm | 0.332 | printed | lens table of Table 12 (Embodiment 12) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
