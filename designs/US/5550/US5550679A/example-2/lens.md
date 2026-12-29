# Zoom projection lens, 9 elements, 104.27 to 166.84 mm, f/3.6 to 4.6

- lens: US5550679A/example-2
- source: US5550679A
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 104.27 to 166.84
- f_number: 3.6 to 4.6
- half_field_deg: 28.55 to 17.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens apparatus having a
plurality of lens groups to perform zooming". It has 9 elements with spherical surfaces only. The
focal length is 104.27 to 166.84 mm at f/3.6 to 4.6, with a half field of 28.55 to 17.35 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 104.27 | 3.6 | 28.55 | 49.9 | 0 | 198 | 14.94417 |
| 2 | 130.34 | not given | not given | 27.31 | 35.01 | 198 | 14.92737 |
| 3 | 166.84 | 4.6 | 17.35 | 7.55 | 86.02 | 198 | 13.19869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.87 | 3.6 | 1.51633 / 64.2 | element 1 |
| 2 | 55.33 | 10.2 | air |  |
| 3 | -1307.57 | 3.2 | 1.51633 / 64.2 | element 2 |
| 4 | 65.22 | 18.68 | air |  |
| 5 | 75.12 | 6.22 | 1.74077 / 27.8 | element 3 |
| 6 | 121.27 | d6 | air |  |
| 7 | 136.24 | 7.7 | 1.66672 / 48.3 | element 4 |
| 8 | -169.24 | 30.1 | air |  |
| 9 | -61.44 | 2.8 | 1.72825 / 28.5 | element 5 |
| 10 | -194.22 | 14.19 | air |  |
| 11 | -139.81 | 3.1 | 1.64769 / 33.8 | element 6 |
| 12 | 286.17 | 2.03 | air |  |
| 13 | -983.59 | 9.47 | 1.51633 / 64.2 | element 7 |
| 14 | -62.8 | 0.2 | air |  |
| 15 | 302.61 | 8.71 | 1.51633 / 64.2 | element 8 |
| 16 | -108.03 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 140 | 12 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.27 | mm | 0.417 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 130.34 | mm | 0.521 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 166.84 | mm | 0.667 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 167.981). One
  of the printed spaces of position 3 is probably slightly off.
