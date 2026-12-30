# Projection zoom lens, 16 elements, 1 to 1.36 mm, f/1.8

- lens: US9164264B2/example-3
- source: US9164264B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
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
apparatus". It has 16 elements with 2 aspheric surfaces. The focal length is 1 to 1.36 mm at f/1.8,
with a half field of 38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/1.8 for
  drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d17 | d28 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 38 | 0.709 | 2.125 | 0.356 | 0.457 | 0.024 | 0.0002726499 | 99.316 |
| 2 | 1.22 | not given | not given | 0.449 | 1.655 | 0.678 | 0.302 | 0.587 | -0.001145659 | 121.165 |
| 3 | 1.36 | not given | not given | 0.3401 | 1.4943 | 0.8929 | 0.104 | 0.8376 | 0.0001955678 | 135.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.58 | 0.179 | 1.8052 / 25.42 |  |
| 2 | 1.658 | 0.382 | air |  |
| 3 | 7.745 | 0.248 | 1.491 / 57.58 | asphere |
| 4 | 3.196 | 0.307 | air | asphere |
| 5 | 3.01 | 0.102 | 1.618 / 63.33 |  |
| 6 | 1.485 | 0.681 | air |  |
| 7 | -2.605 | 0.089 | 1.497 / 81.54 |  |
| 8 | 3.113 | d8 | air |  |
| 9 | 7.541 | 0.486 | 1.7725 / 49.60 |  |
| 10 | -3.143 | d10 | air |  |
| 11 | 3.342 | 0.497 | 1.5955 / 39.24 |  |
| 12 | -1.597 | 0.079 | 1.8467 / 23.78 |  |
| 13 | -2.473 | d13 | air |  |
| 14 | -2.305 | 0.069 | 1.7618 / 26.52 |  |
| 15 | -3.584 | 0.239 | air |  |
| 16 | 72.995 | 0.064 | 1.4875 / 70.23 |  |
| 17 | 2.205 | d17 | air |  |
| 18 | 1.675 | 0.348 | 1.6727 / 32.10 |  |
| 19 | -2.477 | 0.037 | air |  |
| 20 | -3.212 | 0.079 | 1.8061 / 33.27 |  |
| 21 | 1.66 | 0.088 | air |  |
| 22 | 4.255 | 0.269 | 1.4875 / 70.23 |  |
| 23 | -2.207 | 0.122 | air |  |
| 24 | -1.1 | 0.074 | 1.8061 / 33.27 |  |
| 25 | 2.948 | 0.48 | 1.497 / 81.54 |  |
| 26 | -1.69 | 0.01 | air |  |
| 27 | 10.776 | 0.521 | 1.497 / 81.54 |  |
| 28 | -1.789 | d28 | air |  |
| 29 | 4.318 | 0.321 | 1.6968 / 55.53 |  |
| 30 | -8.437 | 1.005 | air |  |
| 31 | infinity | 1.485 | 1.5163 / 64.14 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 22.92454 | -1.399E-02 | 1.4212E-01 | 7.686E-02 | -2.1265E-01 | 5.794E-02 | 9.51E-02 | -3.64E-02 | -4.475E-02 | 3.397E-02 | -6.89E-03 |
| 4 | 1.82614 | -5.1E-03 | 1.0214E-01 | 2.244E-01 | -4.3417E-01 | 1.9222E-01 | 8.545E-02 | -3.389E-02 | -5.622E-02 | 1.928E-02 | 3.06E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.22 | mm | 0.00488 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.36 | mm | 0.00544 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 1.8 is printed in the text behind the table, not for which position; it is taken for
  the first one, whose field is named with it.
- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
