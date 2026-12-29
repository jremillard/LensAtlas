# Zoom lens, 14 elements, 36 to 133.4 mm, f/3.5 to 4.5

- lens: US4629294A/example-5
- source: US4629294A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 133.4
- f_number: 3.5 to 4.5
- half_field_deg: 31 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 36 to 133.4 mm at f/3.5 to 4.5, with a half field of 31 to 9.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31 | 1.612 | 25.569 | 8 | 41.722731 |
| 2 | 85.1 | not given | not given | 18.432 | 10.569 | 3.8 | 63.956754 |
| 3 | 133.4 | 4.5 | 9.2 | 27.964 | 2.069 | 1.42 | 71.801086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.581 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 71.822 | 6.18 | 1.58913 / 61 | element 2 |
| 3 | -174.311 | 0.1 | air |  |
| 4 | 42.926 | 3.86 | 1.62299 / 58.2 | element 3 |
| 5 | 111.308 | d5 | air |  |
| 6 | 137.016 | 1.4 | 1.883 / 40.8 | element 4 |
| 7 | 16.787 | 5.68 | air |  |
| 8 | -31.858 | 1.53 | 1.7859 / 44.2 | element 5 |
| 9 | 251.319 | 0.1 | air |  |
| 10 | 38.134 | 7.06 | 1.72825 / 28.5 | element 6 |
| 11 | -14.903 | 1.3 | 1.834 / 37.2 | element 7 |
| 12 | -71.956 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 138.79 | 3.37 | 1.6968 / 55.5 | element 8 |
| 15 | -114.582 | 0.1 | air |  |
| 16 | 53.085 | 3.17 | 1.6968 / 55.5 | element 9 |
| 17 | 150.399 | 0.1 | air |  |
| 18 | 27.121 | 8.7 | 1.6968 / 55.5 | element 10 |
| 19 | -27.666 | 6.09 | 1.85026 / 32.3 | element 11 |
| 20 | 22.938 | 3.48 | air |  |
| 21 | -587.464 | 3.24 | 1.72342 / 38 | element 12 |
| 22 | -34.51 | d22 | air |  |
| 23 | 87.735 | 3.55 | 1.54072 / 47.2 | element 13 |
| 24 | -23.498 | 1.69 | air |  |
| 25 | -23.707 | 1.4 | 1.83481 / 42.7 | element 14 |
| 26 | -449.648 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 85.1 | mm | 0.34 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 133.4 | mm | 0.534 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 82.9905). With
  10.069 instead of the printed 10.569 for d12 the focal length would be 84.99, so this is probably
  a misprint.
