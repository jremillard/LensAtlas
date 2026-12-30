# Zoom viewfinder with prisms, comparison example 6, magnification 0.38 to 0.87

- lens: US5966244A/comparison-example-6
- source: US5966244A
- example: Comparison Example 6, table 13, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 2
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom viewfinder with a real picture for a compact camera by Minolta, from the patent "Viewfinder
optical system". Two lenses move and make a small picture between two prisms. The prisms turn it
upright, and their curved ends work as field lens and eyepiece. This is a design without a
diffractive face, given for comparison; it shows stronger color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 12.12 | 0.78 |
| 2 | 0.87 | 1.72 | 9.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.349 | 1 | 1.58752 / 30.36 | element 1 |
| 2 | 18.574 | d2 | air |  |
| 3 | 15.494 | 2.8 | 1.49329 / 57.82 | element 2 |
| 4 | -7.97 | d4 | air |  |
| 5 | 40 | 16 | 1.58752 / 30.36 | prism, unfolded, element 3 |
| 6 | infinity | 3 | air |  |
| 7 | 17.489 | 30.712 | 1.49329 / 57.82 | prism, unfolded, element 4 |
| 8 | -10.309 | 18 | air |  |
| 9 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.560000E-04 | -2.660000E-06 |
| 2 | 0 | -5.390000E-04 | 3.650000E-06 |
| 3 | 0 | -5.210000E-04 | 1.040000E-06 |
| 8 | 0 | 6.460000E-05 | 3.780000E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.38 |  | 0.035 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.87 |  | 0.035 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the indices of all examples are those of the e line (546.1 nm). The head said
  the d line before.
- The magnification is printed for an object nearby. For a far object the table gives 0.369 and
  0.840, for one at 3 m, compared with the naked eye at the same place, about 2 percent more. That
  is within 1.5 percent of the printed values.
- The distance of the eye is not printed; 18 mm is assumed. No expected value depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
