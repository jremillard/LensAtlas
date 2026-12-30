# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2

- lens: US8116010B2/example-3
- source: US8116010B2
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2, with a half field of 28.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/2
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 28.7 | 1.02 | 0.088 | -0.008182649 |
| 2 | 1.06 | not given | not given | 0.885 | 0.178 | -0.008822164 |
| 3 | 1.1 | not given | not given | 0.804 | 0.237 | -0.008863918 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.824 | 0.21 | 1.491 / 57.6 | asphere |
| 2 | -2.794 | 0.239 | air | asphere |
| 3 | -2.385 | 0.084 | 1.4875 / 70.2 |  |
| 4 | 0.896 | d4 | air |  |
| 5 | infinity | 0.315 | air | mask |
| 6 | 4.834 | 0.159 | 1.7725 / 49.6 |  |
| 7 | -3.249 | 1.399 | air |  |
| 8 | infinity | 0.157 | air | mask |
| 9 | 11.304 | 0.299 | 1.5686 / 58.6 | asphere |
| 10 | -1.387 | d10 | air | asphere |
| 11 | -1.651 | 0.066 | 1.7552 / 27.5 |  |
| 12 | 3.689 | 0.315 | 1.5638 / 60.7 |  |
| 13 | -1.975 | 0.334 | air |  |
| 14 | 2.238 | 0.221 | 1.6031 / 60.6 |  |
| 15 | 380.754 | 0.666 | air |  |
| 16 | infinity | 1.363 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.89661 | -2.97029E-01 | 2.09319E+00 | -2.58938E+00 | 8.69E-01 | 6.17035E-01 | 1.14251E+00 | -1.49546E+00 | 5.06644E-01 | -4.39767E+00 | 4.32737E+00 | 1.45235E+01 | -3.96647E+01 | 3.92619E+01 | -1.42811E+01 |
| 2 | 6.14787 | -2.78596E-01 | 1.84297E+00 | -8.03066E-01 | -4.7E+00 | 6.83226E+00 | 2.7251E+00 | -5.232E+00 | -7.68876E+00 | 1.15277E+01 | -1.79045E+01 | 3.78223E+01 | -5.23687E+01 | 6.28225E+01 | -3.6518E+01 |
| 9 | 0 | 0 | -2.7282E-03 | 0 | -6.87469E-03 | 0 | -1.68442E-02 | 0 | -1.27585E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 5.19166E-02 | 0 | 3.06908E-02 | 0 | -6.21477E-02 | 0 | -8.03048E-02 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
