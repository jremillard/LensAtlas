# Projection lens with variable focal length, 8 elements, 1 mm, f/2.1

- lens: US8270091B2/example-1
- source: US8270091B2
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 8 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.1, with a half field of 26.3 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.1 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d19 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.1 | 26.3 | 0.761 | 0.093 | 0.001190748 | 109.85 |
| 2 | not given | not given | not given | 0.492 | 0.296 | 0.002019041 | 109.85 |
| 3 | 1 | not given | not given | 0.747 | 0.093 | 0.001363792 | 470.85 |
| 4 | not given | not given | not given | 0.479 | 0.296 | 0.001578245 | 470.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.709 | 0.127 | 1.491 / 57.6 | asphere |
| 2 | 5.884 | 0.283 | air | asphere |
| 3 | -163.042 | 0.061 | 1.5163 / 64.1 |  |
| 4 | 1.07 | d4 | air |  |
| 5 | 2.203 | 0.182 | 1.8061 / 40.9 |  |
| 6 | -6.179 | 0.494 | air |  |
| 7 | infinity | 1 | air | mask, stop |
| 8 | 5.46 | 0.131 | 1.713 / 53.9 |  |
| 9 | -1.755 | d9 | air |  |
| 10 | -1.156 | 0.047 | 1.8052 / 25.4 |  |
| 11 | 2.214 | 0.103 | air |  |
| 12 | -1.469 | 0.257 | 1.623 / 58.2 |  |
| 13 | -1.254 | 0.056 | air |  |
| 14 | 3.832 | 0.286 | 1.623 / 58.2 |  |
| 15 | -1.502 | 0.111 | air |  |
| 16 | 1.723 | 0.211 | 1.623 / 58.2 |  |
| 17 | 5.68 | 0.731 | air |  |
| 18 | infinity | 1.116 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6904E-02 | 1.1528E+00 | 9.3333E-01 | -8.3828E+00 | 1.6546E+01 | -1.7465E+01 | 1.0207E+01 | -2.5691E+00 |
| 2 | 0 | 5.704E-03 | 1.6987E+00 | -2.5955E+00 | 4.4328E+00 | -7.6542E+00 | 6.7226E+00 | -1.4115E+00 | -6.4643E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
