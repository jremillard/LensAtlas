# Projection zoom lens, 15 elements, 1 to 1.25 mm, f/1.81

- lens: US9164264B2/example-2
- source: US9164264B2
- example: Example 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.25
- f_number: 1.81
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 15 elements with 2 aspheric surfaces. The focal length is 1 to 1.25 mm at f/1.81,
with a half field of 39.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/1.81
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d15 | d26 | d30 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.81 | 39.9 | 0.721 | 1.386 | 0.343 | 0.47 | 0.025 | 0.0007722924 | 102.039 |
| 2 | 1.15 | not given | not given | 0.53 | 1.202 | 0.536 | 0.245 | 0.43 | 0.0002677158 | 117.345 |
| 3 | 1.25 | not given | not given | 0.4457 | 1.092 | 0.6646 | 0.1053 | 0.6354 | -0.0003588099 | 127.549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.988 | 0.184 | 1.8052 / 25.42 |  |
| 2 | 1.912 | 0.43 | air |  |
| 3 | 150.735 | 0.255 | 1.491 / 57.58 | asphere |
| 4 | 5.231 | 0.211 | air | asphere |
| 5 | 2.431 | 0.153 | 1.618 / 63.33 |  |
| 6 | 1.416 | 0.96 | air |  |
| 7 | -2.453 | 0.092 | 1.497 / 81.54 |  |
| 8 | 4.129 | d8 | air |  |
| 9 | 33.285 | 0.476 | 1.804 / 46.57 |  |
| 10 | -3.093 | d10 | air |  |
| 11 | 2.892 | 0.715 | 1.5955 / 39.24 |  |
| 12 | -1.859 | 0.125 | 1.8467 / 23.78 |  |
| 13 | -2.899 | d13 | air |  |
| 14 | -3.452 | 0.102 | 1.5317 / 48.84 |  |
| 15 | 2.579 | d15 | air |  |
| 16 | 2.628 | 0.357 | 1.5955 / 39.24 |  |
| 17 | -10.126 | 0.472 | air |  |
| 18 | 5.469 | 0.068 | 1.762 / 40.10 |  |
| 19 | 1.764 | 0.081 | air |  |
| 20 | 4.069 | 0.26 | 1.497 / 81.54 |  |
| 21 | -2.674 | 0.206 | air |  |
| 22 | -1.251 | 0.077 | 1.8 / 29.84 |  |
| 23 | 3.129 | 0.439 | 1.497 / 81.54 |  |
| 24 | -1.758 | 0.276 | air |  |
| 25 | 12.675 | 0.497 | 1.497 / 81.54 |  |
| 26 | -1.863 | d26 | air |  |
| 27 | 4.301 | 0.315 | 1.7859 / 44.20 |  |
| 28 | -13.68 | 0.973 | air |  |
| 29 | infinity | 1.525 | 1.5163 / 64.14 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 8122.87487 | -6.729E-02 | 2.771E-01 | -3.035E-02 | -1.7821E-01 | 6.165E-02 | 8.08E-02 | -3.108E-02 | -3.643E-02 | 2.735E-02 | -5.42E-03 |
| 4 | 1.72812 | -5.444E-02 | 2.2017E-01 | 1.171E-01 | -3.58E-01 | 1.5932E-01 | 5.686E-02 | -1.888E-02 | -3.099E-02 | 9.8E-03 | 8E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.15 | mm | 0.0046 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.25 | mm | 0.005 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 1.81 is printed in the text behind the table, not for which position; it is taken for
  the first one, whose field is named with it.
- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
