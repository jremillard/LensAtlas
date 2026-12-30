# Zoom projection lens, 18 elements, 10 to 19 mm

- lens: US8922905B2/example-3
- source: US8922905B2
- example: Example 3, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by FUJIFILM Corporation from the patent "Variable-magnification projection
optical system and projection display device". It has 18 elements with spherical surfaces only. The
focal length is 10 to 19 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d18 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | not given | not given | 2.4101 | 22.828 | 1.1254 | 0.482 | -0.000208 |
| 2 | 15.3 | not given | not given | 8.2269 | 15.6762 | 0.3828 | 2.5595 | -0.026242 |
| 3 | 19 | not given | not given | 10.4713 | 12.2147 | 0.2409 | 3.9186 | -0.052493 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.2397 | 0.6749 | 1.74 / 28.3 | element 1 |
| 2 | 21.9752 | 3.2043 | air |  |
| 3 | 26.2266 | 2.4756 | 1.618 / 63.33 | element 2 |
| 4 | 693.8277 | 0.0694 | air |  |
| 5 | 30.3812 | 2.3129 | 1.61272 / 58.72 | element 3 |
| 6 | -142.4831 | d6 | air |  |
| 7 | 30.1309 | 1.6069 | 1.60311 / 60.64 | element 4 |
| 8 | 11.1181 | 1.8437 | air |  |
| 9 | -32.923 | 0.4339 | 1.58913 / 61.14 | element 5 |
| 10 | 11.2571 | 0.8303 | air |  |
| 11 | 12.6858 | 1.1149 | 1.80518 / 25.42 | element 6 |
| 12 | 23.9906 | d12 | air |  |
| 13 | 36.3611 | 0.4178 | 1.80518 / 25.42 | element 7 |
| 14 | 17.2154 | 0.5894 | air |  |
| 15 | 39.3246 | 1.2113 | 1.79952 / 42.22 | element 8 |
| 16 | -58.9692 | d16 | air |  |
| 17 | 14.3403 | 2.8922 | 1.497 / 81.61 | element 9 |
| 18 | -28.2078 | d18 | air |  |
| 19 | -79.4285 | 0.3374 | 1.51742 / 52.43 | element 10 |
| 20 | 8.9377 | 0.0482 | air |  |
| 21 | 8.3521 | 2.2495 | 1.8061 / 33.27 | element 11 |
| 22 | 17.3995 | 0.0484 | air |  |
| 23 | infinity | 8.3119 | air | stop |
| 24 | -10.0055 | 0.2571 | 1.51742 / 52.43 | element 12 |
| 25 | 10.3646 | 0.5626 | air |  |
| 26 | 1329.8286 | 1.5733 | 1.713 / 53.87 | element 13 |
| 27 | -26.2825 | 0.1554 | air |  |
| 28 | -45.4821 | 1.8823 | 1.497 / 81.61 | element 14 |
| 29 | -5.6319 | 0.064 | air |  |
| 30 | -5.4781 | 0.3535 | 1.804 / 46.57 | element 15 |
| 31 | -20.1459 | 0.0482 | air |  |
| 32 | 55.2539 | 0.3535 | 1.801 / 34.97 | element 16 |
| 33 | 15.3483 | 0.0177 | air |  |
| 34 | 15.5865 | 2.307 | 1.497 / 81.61 | element 17 |
| 35 | -11.0668 | 0.0483 | air |  |
| 36 | 22.4055 | 2.3476 | 1.497 / 81.61 | element 18 |
| 37 | -12.3193 | 3.4692 | air |  |
| 38 | infinity | 18.72 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4821 | 1.50847 / 61.19 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.3 | mm | 0.0612 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
