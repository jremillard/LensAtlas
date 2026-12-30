# Projection zoom lens, 11 elements, 1 to 1.8 mm, f/1.7 to 2.18

- lens: US8270092B2/example-13
- source: US8270092B2
- example: Example 13, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.8
- f_number: 1.7 to 2.18
- half_field_deg: 32.7 to 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.8 mm at
f/1.7 to 2.18, with a half field of 32.7 to 19.3 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.7 | 32.7 | 1.781 | 1.829 | 0.175 | 0.028 | -5.38404e-05 | 93.012 |
| 2 | 1.48 | not given | not given | 0.908 | 1.386 | 0.839 | 0.674 | 7.74242e-05 | 132.313 |
| 3 | 1.8 | 2.18 | 19.3 | 0.639 | 0.895 | 1.183 | 1.086 | 0.002595004 | 149.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.04 | 0.246 | 1.491 / 57.6 | asphere |
| 2 | 6.929 | 0.633 | air | asphere |
| 3 | -3.867 | 0.088 | 1.6968 / 55.5 |  |
| 4 | 1.755 | d4 | air |  |
| 5 | -290.004 | 0.265 | 1.834 / 37.2 |  |
| 6 | -5.173 | 0.006 | air |  |
| 7 | 2.545 | 0.232 | 1.7995 / 42.2 |  |
| 8 | 10.535 | d8 | air |  |
| 9 | 2.226 | 0.224 | 1.5638 / 60.7 |  |
| 10 | -15.478 | d10 | air |  |
| 11 | -3.5 | 0.059 | 1.8052 / 25.4 |  |
| 12 | 1.952 | 0.064 | air |  |
| 13 | 73.606 | 0.159 | 1.6516 / 58.5 |  |
| 14 | -1.865 | 0.07 | air |  |
| 15 | -1.041 | 0.088 | 1.8052 / 25.4 |  |
| 16 | 2.902 | 0.442 | 1.64 / 60.1 |  |
| 17 | -1.54 | 0.082 | air |  |
| 18 | 9.358 | 0.292 | 1.8467 / 23.8 |  |
| 19 | -2.88 | d19 | air |  |
| 20 | 4.462 | 0.291 | 1.5638 / 60.7 |  |
| 21 | -4.427 | 0.713 | air |  |
| 22 | infinity | 1.539 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -78.7326 | 8.7886E-02 | -3.1583E-02 | 9.7073E-03 | -1.0453E-03 |
| 2 | -81 | 9.8226E-02 | -5.384E-02 | 1.6119E-02 | -2.8771E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 25 |
| f_2 | focal length | position 2 | 1.48 | mm | 0.00592 | printed | Table 25 |
| f_3 | focal length | position 3 | 1.8 | mm | 0.0072 | printed | Table 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
