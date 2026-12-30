# Projection lens with variable focal length, 7 elements, 1 to 1.2 mm, f/2.1

- lens: US8116010B2/example-16
- source: US8116010B2
- example: Example 16, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 2.1
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal length is
1 to 1.2 mm at f/2.1, with a half field of 28.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.1 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.1 | 28.1 | 0.596 | 1.101 | 0.142 | 0.183 | 0.0001053624 |
| 2 | 1.12 | not given | not given | 0.426 | 0.971 | 0.435 | 0.189 | -0.001897473 |
| 3 | 1.2 | not given | not given | 0.339 | 0.893 | 0.618 | 0.172 | -0.003789011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.31 | 0.166 | 1.491 / 57.6 | asphere |
| 2 | -2.188 | 0.362 | air | asphere |
| 3 | -2.704 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 1.145 | d4 | air |  |
| 5 | 3.035 | 0.252 | 1.804 / 46.6 |  |
| 6 | -3.395 | 0.835 | air |  |
| 7 | infinity | d7 | air | mask |
| 8 | -96.49 | 0.14 | 1.713 / 53.9 |  |
| 9 | -1.753 | d9 | air |  |
| 10 | -1.385 | 0.058 | 1.7847 / 26.3 |  |
| 11 | 2.452 | 0.048 | air |  |
| 12 | 20.305 | 0.334 | 1.713 / 53.9 |  |
| 13 | -1.661 | d13 | air |  |
| 14 | 2.156 | 0.314 | 1.713 / 53.9 |  |
| 15 | -3.146 | 0.753 | air |  |
| 16 | infinity | 1.268 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -11.69145 | -6.71645E-02 | 1.35165E+00 | -1.27867E+00 | 1.05577E-01 | -1.85155E-02 | 6.35804E-01 | -1.56238E-01 | 3.28155E-01 | -1.36382E+00 | 6.23476E-01 | 2.73734E+00 | -6.9536E+00 | 6.89594E+00 | -2.44708E+00 |
| 2 | -14.16051 | -2.99078E-02 | 1.35724E+00 | 7.94719E-02 | -3.21556E+00 | 2.41653E+00 | 1.23564E+00 | -4.56259E-01 | -9.37813E-01 | 2.53372E+00 | -7.48528E+00 | 4.61811E+00 | -6.93237E+00 | 1.95132E+01 | -1.24593E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 16 |
| f_2 | focal length | position 2 | 1.12 | mm | 0.00448 | printed | Table 16 |
| f_3 | focal length | position 3 | 1.2 | mm | 0.0048 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
