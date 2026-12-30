# Projection zoom lens, 16 elements, 1 to 1.29 mm, f/2.6

- lens: US8179607B2/example-3
- source: US8179607B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection-type display
apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.29 mm at
f/2.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d18 | d20 | d21 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.6 | not given | 0.509 | 2.143 | 0.099 | 0.968 | 0.05 | -0.01022898 |
| 2 | 1.16 | 2.6 | not given | 0.329 | 1.628 | 0.487 | 0.882 | 0.443 | -0.01364958 |
| 3 | 1.29 | 2.6 | not given | 0.26 | 1.208 | 0.767 | 0.803 | 0.731 | -0.01686411 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.897 | 0.392 | 1.804 / 46.6 |  |
| 2 | 30.901 | 0.008 | air |  |
| 3 | 3.205 | 0.1 | 1.497 / 81.5 |  |
| 4 | 1.769 | 0.309 | air |  |
| 5 | 4.786 | 0.084 | 1.497 / 81.5 |  |
| 6 | 2.077 | 0.444 | air |  |
| 7 | -3.079 | 0.074 | 1.8052 / 25.4 |  |
| 8 | 7.559 | 0.176 | air |  |
| 9 | 4.512 | 0.304 | 1.5174 / 52.4 |  |
| 10 | -2.792 | 0.008 | air |  |
| 11 | 5.259 | 0.06 | 1.497 / 81.5 |  |
| 12 | 1.803 | 0.248 | air |  |
| 13 | -3.935 | 0.06 | 1.497 / 81.5 |  |
| 14 | 2.613 | d14 | air |  |
| 15 | 3.622 | 0.06 | 1.8061 / 33.3 |  |
| 16 | 1.953 | 0.564 | air |  |
| 17 | 3.26 | 0.182 | 1.699 / 30.1 |  |
| 18 | -5.59 | d18 | air |  |
| 19 | 2.944 | 0.149 | 1.497 / 81.5 |  |
| 20 | -18.899 | d20 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 2.863 | 0.052 | 1.5955 / 39.2 |  |
| 23 | 1.773 | 0.295 | air |  |
| 24 | -1.199 | 0.058 | 1.8348 / 42.7 |  |
| 25 | 5.252 | 0.237 | 1.497 / 81.5 |  |
| 26 | -1.634 | 0.006 | air |  |
| 27 | 13.464 | 0.28 | 1.4388 / 94.9 |  |
| 28 | -1.668 | 0.006 | air |  |
| 29 | 8.843 | 0.217 | 1.497 / 81.5 |  |
| 30 | -2.69 | d30 | air |  |
| 31 | 2.788 | 0.179 | 1.497 / 81.5 |  |
| 32 | infinity | 1.582 | air |  |
| 33 | infinity | 1.538 | 1.5163 / 64.1 | plane plate |
| 34 | infinity | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.16 | mm | 0.00464 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.29 | mm | 0.00516 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the words "aperture stop" beside surface 22, the front of a lens. Surface 21, a
  plane surface in air just before it, is taken as the stop, as in examples 1 and 2.
- The patent prints 0.52 as the diameter of the aperture stop. By the F-number and the lens table
  the diameter is 0.97 to 1.02, so the printed value is about the radius.
- The patent scales all lengths so that the focal length of the first position is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
