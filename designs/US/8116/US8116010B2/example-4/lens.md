# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-4
- source: US8116010B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.46 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.6 | 0.75 | 0.105 | 0.0001128061 |
| 2 | 1.06 | not given | not given | 0.616 | 0.163 | -0.0007552967 |
| 3 | 1.1 | not given | not given | 0.534 | 0.202 | -0.001324759 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.112 | 0.065 | 1.4875 / 70.2 |  |
| 2 | 0.977 | 0.203 | air |  |
| 3 | -7.308 | 0.157 | 1.491 / 57.6 | asphere |
| 4 | 4.723 | d4 | air | asphere |
| 5 | 3.085 | 0.213 | 1.834 / 37.2 |  |
| 6 | -3.786 | 0.68 | air |  |
| 7 | infinity | 0.655 | air | mask |
| 8 | 3.115 | 0.269 | 1.5686 / 58.6 | asphere |
| 9 | -1.146 | d9 | air | asphere |
| 10 | -1.331 | 0.06 | 1.8052 / 25.4 |  |
| 11 | 1.491 | 0.479 | air |  |
| 12 | -7.412 | 0.314 | 1.5891 / 61.1 |  |
| 13 | -1.288 | 0.005 | air |  |
| 14 | 2.579 | 0.338 | 1.5891 / 61.1 |  |
| 15 | -2.514 | 0.785 | air |  |
| 16 | infinity | 1.271 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 88.97791 | -2.09806E-01 | 2.37494E+00 | -2.53E+00 | 3.13E-01 | 3.00233E-01 | 2.0802E+00 | -2.60599E-01 | 3.92813E-01 | -6.87878E+00 | 1.05687E+00 | 1.42571E+01 | -3.42406E+01 | 5.13254E+01 | -2.75356E+01 |
| 4 | -38.35042 | -1.29365E-01 | 1.57405E+00 | 6.46E-01 | -6.46E+00 | 5.95628E+00 | 3.77463E+00 | -2.36875E+00 | -5.77412E+00 | 7.70609E+00 | -3.05282E+01 | 2.92867E+01 | -3.26734E+01 | 1.23894E+02 | -1.04232E+02 |
| 8 | 0 | 0 | -1.55721E-01 | 0 | -1.14746E+00 | 0 | 4.76642E+00 | 0 | -3.74955E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -4.41173E-02 | 0 | -4.5914E-01 | 0 | -1.6531E+00 | 0 | -1.19278E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 4 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
