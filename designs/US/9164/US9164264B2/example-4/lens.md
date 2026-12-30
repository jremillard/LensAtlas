# Projection zoom lens, 15 elements, 1 to 1.36 mm, f/1.8

- lens: US9164264B2/example-4
- source: US9164264B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.36
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 15 elements with 2 aspheric surfaces. The focal length is 1 to 1.36 mm at f/1.8,
with a half field of 38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/1.8 for
  drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d15 | d26 | d30 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 38 | 0.668 | 2.154 | 0.514 | 0.391 | 0.014 | -0.00202087 | 99.524 |
| 2 | 1.22 | not given | not given | 0.443 | 1.653 | 0.871 | 0.286 | 0.485 | -0.002036546 | 121.419 |
| 3 | 1.36 | not given | not given | 0.351 | 1.4857 | 1.1049 | 0.104 | 0.6919 | -0.002097769 | 135.352 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.823 | 0.225 | 1.801 / 34.97 |  |
| 2 | 1.486 | 0.375 | air |  |
| 3 | 2.849 | 0.261 | 1.491 / 57.58 | asphere |
| 4 | 1.187 | 0.816 | air | asphere |
| 5 | -2.65 | 0.095 | 1.497 / 81.54 |  |
| 6 | 2.938 | d6 | air |  |
| 7 | 7.213 | 0.463 | 1.804 / 46.57 |  |
| 8 | -3.313 | d8 | air |  |
| 9 | 3.403 | 0.434 | 1.5814 / 40.75 |  |
| 10 | -1.708 | 0.082 | 1.8467 / 23.78 |  |
| 11 | -2.594 | d11 | air |  |
| 12 | -2.028 | 0.073 | 1.7618 / 26.52 |  |
| 13 | -2.895 | 0.213 | air |  |
| 14 | 136.147 | 0.072 | 1.6204 / 60.29 |  |
| 15 | 2.708 | d15 | air |  |
| 16 | 1.599 | 0.347 | 1.6727 / 32.10 |  |
| 17 | -2.479 | 0.032 | air |  |
| 18 | -3.319 | 0.069 | 1.8 / 29.84 |  |
| 19 | 1.704 | 0.089 | air |  |
| 20 | 3.922 | 0.264 | 1.4875 / 70.23 |  |
| 21 | -2.103 | 0.101 | air |  |
| 22 | -1.195 | 0.075 | 1.8061 / 33.27 |  |
| 23 | 2.305 | 0.476 | 1.497 / 81.54 |  |
| 24 | -1.836 | 0.01 | air |  |
| 25 | 6.883 | 0.467 | 1.497 / 81.54 |  |
| 26 | -2.038 | d26 | air |  |
| 27 | 4.949 | 0.281 | 1.8061 / 33.27 |  |
| 28 | -9.796 | 0.961 | air |  |
| 29 | infinity | 1.488 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2.80853 | -8.41E-03 | 2.524E-02 | 1.1841E-01 | -2.4839E-01 | 9.359E-02 | 9.152E-02 | -5.901E-02 | -4.528E-02 | 4.847E-02 | -1.238E-02 |
| 4 | -1.14697 | -6.1E-04 | 5.109E-02 | 1.9728E-01 | -3.4373E-01 | 1.119E-01 | 8.015E-02 | 1.25E-02 | -5.993E-02 | -3.007E-02 | 3.281E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.22 | mm | 0.00488 | printed | Table 4 |
| f_3 | focal length | position 3 | 1.36 | mm | 0.00544 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 1.8 is printed in the text behind the table, not for which position; it is taken for
  the first one, whose field is named with it.
- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
