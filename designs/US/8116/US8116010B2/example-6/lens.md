# Projection lens with variable focal length, 8 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-6
- source: US8116010B2
- example: Example 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 8 elements with 1 aspheric surface. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52 behind surface 8, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.3 | 1.116 | 0.139 | 0.000645361 |
| 2 | 1.06 | not given | not given | 0.955 | 0.222 | -0.0008474497 |
| 3 | 1.1 | not given | not given | 0.857 | 0.277 | -0.001426915 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.921 | 0.09 | 1.4875 / 70.2 |  |
| 2 | 1.128 | 0.008 | 1.5277 / 41.9 |  |
| 3 | 0.98 | 0.35 | air | asphere |
| 4 | 3.579 | 0.064 | 1.4875 / 70.2 |  |
| 5 | 1.205 | d5 | air |  |
| 6 | 2.139 | 0.245 | 1.804 / 46.6 |  |
| 7 | -12.525 | 0.886 | air |  |
| 8 | infinity | 0.941 | air | mask |
| 9 | 4.933 | 0.118 | 1.788 / 47.4 |  |
| 10 | -2.301 | d10 | air |  |
| 11 | -0.993 | 0.057 | 1.8052 / 25.4 |  |
| 12 | 2.471 | 0.216 | air |  |
| 13 | 7.834 | 0.39 | 1.713 / 53.9 |  |
| 14 | -1.18 | 0.168 | air |  |
| 15 | 2.143 | 0.218 | 1.713 / 53.9 |  |
| 16 | -61.078 | 0.554 | air |  |
| 17 | infinity | 1.266 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.34019E-02 | -1.41664E-01 | 1.77179E-01 | -2.52041E-01 | -1.10171E-01 | 1.57399E-01 | 2.01277E-01 | -5.72984E-03 | -3.18941E-01 | -4.31501E-01 | -1.11313E-01 | 6.10592E-01 | 1.0407E+00 | -1.19678E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 6 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
