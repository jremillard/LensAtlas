# Zoom viewfinder with prisms and a diffractive face, embodiment 10, magnification 0.38 to 0.88

- lens: US5966244A/embodiment-10
- source: US5966244A
- example: Embodiment 10, table 10, in text.md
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
upright, and their curved ends work as field lens and eyepiece. The last face carries a pattern of
fine rings that takes away the color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 12.12 | 0.78 |
| 2 | 0.88 | 1.55 | 9.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.349 | 1 | 1.58752 / 30.36 | element 1 |
| 2 | 18.574 | d2 | air |  |
| 3 | 23.83 | 2.8 | 1.49329 / 57.82 | element 2 |
| 4 | -6.844 | d4 | air |  |
| 5 | 40 | 16 | 1.58752 / 30.36 | prism, unfolded, element 3 |
| 6 | infinity | 3 | air |  |
| 7 | 17.489 | 31.92 | 1.58752 / 30.36 | prism, unfolded, element 4 |
| 8 | -12.83432 | 0 | 10001 / -3.45 | diffractive element, layer of index 10001 |
| 9 | -12.834261 | 18 | air |  |
| 10 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.380000E-04 | -2.650000E-06 |
| 2 | 0 | -5.760000E-04 | 3.660000E-06 |
| 3 | 0 | -5.390000E-04 | 8.600000E-07 |
| 8 | 0 | 2.100000E-06 | 3.110000E-08 |
| 9 | 0 | 2.100000E-06 | 3.110000E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.38 |  | 0.035 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.88 |  | 0.035 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the indices of all examples are those of the e line (546.1 nm). The head said
  the d line before.
- The magnification is printed for an object nearby. For a far object the table gives 0.374 and
  0.857, for one at 3 m, compared with the naked eye at the same place, about 2 percent more. That
  is within 1.5 percent of the printed values.
- The distance of the eye is not printed; 18 mm is assumed. No expected value depends on it.
- The diffractive face is written as in the patent, by the ultra-high index method: a layer
  without thickness with the index 10001 at the e line and an Abbe number of -3.45.
- The table was read by an AI from the text of the patent and traced before it was taken.
