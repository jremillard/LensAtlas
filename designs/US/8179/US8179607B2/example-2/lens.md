# Projection zoom lens, 17 elements, 1 to 1.3 mm, f/2.5

- lens: US8179607B2/example-2
- source: US8179607B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.3
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection-type display
apparatus". It has 17 elements with spherical surfaces only. The focal length is 1 to 1.3 mm at
f/2.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d19 | d21 | d22 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | not given | 0.686 | 2.03 | 0.106 | 0.921 | 0.053 | -0.01113457 |
| 2 | 1.2 | 2.5 | not given | 0.468 | 1.23 | 0.798 | 0.77 | 0.53 | -0.01635357 |
| 3 | 1.3 | 2.5 | not given | 0.404 | 0.837 | 1.091 | 0.701 | 0.764 | -0.01930158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.17 | 0.37 | 1.7725 / 49.6 |  |
| 2 | 115.079 | 0.009 | air |  |
| 3 | 3.892 | 0.107 | 1.497 / 81.5 |  |
| 4 | 1.882 | 0.362 | air |  |
| 5 | 7 | 0.09 | 1.497 / 81.5 |  |
| 6 | 2.18 | 0.487 | air |  |
| 7 | -2.886 | 0.079 | 1.8081 / 22.8 |  |
| 8 | -34.641 | 0.265 | air |  |
| 9 | 7.148 | 0.289 | 1.533 / 48.8 |  |
| 10 | -3.026 | 0.009 | air |  |
| 11 | 17.56 | 0.071 | 1.497 / 81.5 |  |
| 12 | 2.04 | 0.231 | air |  |
| 13 | -5.901 | 0.075 | 1.497 / 81.5 |  |
| 14 | 2.79 | d14 | air |  |
| 15 | -2.991 | 0.064 | 1.8449 / 38.6 |  |
| 16 | 2.215 | 0.318 | 1.6158 / 36.4 |  |
| 17 | -2.271 | 0.327 | air |  |
| 18 | 3.039 | 0.219 | 1.6119 / 36.8 |  |
| 19 | -7.388 | d19 | air |  |
| 20 | 3.514 | 0.17 | 1.4388 / 94.9 |  |
| 21 | -13.731 | d21 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | 2.467 | 0.056 | 1.58 / 40.0 |  |
| 24 | 1.64 | 0.347 | air |  |
| 25 | -1.096 | 0.062 | 1.8165 / 42.2 |  |
| 26 | 8.67 | 0.283 | 1.497 / 81.5 |  |
| 27 | -1.505 | 0.007 | air |  |
| 28 | -23.916 | 0.252 | 1.497 / 81.5 |  |
| 29 | -1.962 | 0.006 | air |  |
| 30 | 15.36 | 0.302 | 1.4388 / 94.9 |  |
| 31 | -1.997 | d31 | air |  |
| 32 | 3.518 | 0.234 | 1.497 / 81.5 |  |
| 33 | -14.076 | 1.552 | air |  |
| 34 | infinity | 1.861 | 1.5163 / 64.1 | plane plate |
| 35 | infinity | d35 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.3 | mm | 0.0052 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.556 as the diameter of the aperture stop. By the F-number and the lens table
  the diameter is 1.05 to 1.10, so the printed value is about the radius.
- The patent scales all lengths so that the focal length of the first position is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
