# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2

- lens: US8116010B2/example-9
- source: US8116010B2
- example: Example 9, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2, with a half field of 28.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/2
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 28.3 | 0.923 | 0.105 | 0.668 | -0.0101345 |
| 2 | 1.06 | not given | not given | 0.799 | 0.16 | 0.69 | -0.01151563 |
| 3 | 1.1 | not given | not given | 0.723 | 0.197 | 0.705 | -0.01212103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.299 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | 3.14 | 0.358 | air | asphere |
| 3 | -3.495 | 0.063 | 1.4875 / 70.2 |  |
| 4 | 0.943 | d4 | air |  |
| 5 | 2.144 | 0.179 | 1.804 / 46.6 |  |
| 6 | -4.596 | 0.157 | air |  |
| 7 | infinity | 1.019 | air | mask |
| 8 | 9.512 | 0.313 | 1.5686 / 58.6 | asphere |
| 9 | -1.124 | d9 | air | asphere |
| 10 | -1.119 | 0.06 | 1.8052 / 25.4 |  |
| 11 | 2.037 | 0.145 | air |  |
| 12 | -5.837 | 0.391 | 1.713 / 53.9 |  |
| 13 | -1.509 | 0.005 | air |  |
| 14 | 2.67 | 0.356 | 1.713 / 53.9 |  |
| 15 | -2.162 | d15 | air |  |
| 16 | infinity | 1.268 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -90.88598 | -1.78577E-01 | 1.29324E+00 | -1.43352E+00 | 6.80819E-01 | -4.00403E-01 | 1.07004E+00 | -6.73289E-01 | 1.41183E+00 | -4.73125E+00 | 3.22017E+00 | 1.38705E+01 | -4.15035E+01 | 4.53539E+01 | -1.7671E+01 |
| 2 | -90.99957 | -1.24648E-01 | 1.23654E+00 | 7.92092E-01 | -6.07632E+00 | 5.82185E+00 | 3.14279E+00 | -2.45136E+00 | -4.5706E+00 | 1.00262E+01 | -3.04151E+01 | 2.7516E+01 | -4.13654E+01 | 1.21484E+02 | -9.08613E+01 |
| 8 | 0 | 0 | -2.18627E-01 | 0 | -1.22597E+00 | 0 | 3.89111E+00 | 0 | -2.16416E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -1.06853E-01 | 0 | -7.26384E-01 | 0 | 4.72293E-01 | 0 | -6.76597E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 9 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
