# Projection zoom lens, 11 elements, 1 to 1.66 mm, f/1.7 to 2.11

- lens: US8270092B2/example-4
- source: US8270092B2
- example: Example 4, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.66
- f_number: 1.7 to 2.11
- half_field_deg: 31.1 to 19.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.66 mm at
f/1.7 to 2.11, with a half field of 31.1 to 19.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 31.1 | 1.314 | 1.508 | 0.223 | 0.026 | 0.001545069 | 93.222 |
| 2 | 1.4 | not given | not given | 0.718 | 0.924 | 0.873 | 0.551 | 0.001414574 | 130.498 |
| 3 | 1.66 | 2.11 | 19.6 | 0.524 | 0.458 | 1.207 | 0.875 | 0.001346973 | 154.899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.096 | 0.212 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.627 | air | asphere |
| 3 | -3.58 | 0.087 | 1.6385 / 55.4 |  |
| 4 | 1.861 | d4 | air |  |
| 5 | 52.157 | 0.197 | 1.834 / 37.2 |  |
| 6 | -3.864 | 0.017 | air |  |
| 7 | 1.956 | 0.188 | 1.834 / 37.2 |  |
| 8 | 3.666 | d8 | air |  |
| 9 | 2.382 | 0.19 | 1.4875 / 70.2 |  |
| 10 | -8.798 | d10 | air |  |
| 11 | -2.609 | 0.057 | 1.8467 / 23.8 |  |
| 12 | 2.419 | 0.074 | air |  |
| 13 | -20.334 | 0.158 | 1.7725 / 49.6 |  |
| 14 | -1.718 | 0.079 | air |  |
| 15 | -0.961 | 0.069 | 1.8052 / 25.4 |  |
| 16 | 3.265 | 0.378 | 1.6031 / 60.6 |  |
| 17 | -1.433 | 0.033 | air |  |
| 18 | 16.016 | 0.312 | 1.8052 / 25.4 |  |
| 19 | -2.01 | d19 | air |  |
| 20 | 3.146 | 0.257 | 1.6031 / 60.6 |  |
| 21 | -7.852 | 0.701 | air |  |
| 22 | infinity | 1.504 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.9973 | 2.9467E-01 | -3.907E-02 | -3.5461E-01 | 3.5538E-01 | -1.114E-01 | 2.9809E-02 | -5.9436E-02 | 3.2601E-02 | 1.292E-02 | -1.6142E-02 | 4.102E-03 |
| 2 | 0 | 3.7994E-01 | -4.8095E-01 | 7.1945E-01 | -8.4803E-01 | 2.6702E-01 | 4.3195E-01 | -3.5526E-01 | 4.6397E-02 | -9.913E-02 | 1.5784E-01 | -5.6164E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 7 |
| f_3 | focal length | position 3 | 1.66 | mm | 0.00664 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
