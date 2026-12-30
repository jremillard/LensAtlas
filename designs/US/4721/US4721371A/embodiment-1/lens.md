# Zoom lens, 5 elements, 41.4 to 62.2 mm, f/5.6 to 6.3

- lens: US4721371A/embodiment-1
- source: US4721371A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41.4 to 62.2
- f_number: 5.6 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus for lens-shutter cameras, from the patent "Variable focal length lens
system". Three positive and negative lenses in front form the picture, and a single hollow lens
behind them makes it larger. Moving the two groups apart and forward changes the focal length. A
weak plastic lens stands near the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.715 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 41.4 | 5.6 | 16.95 | 9.97 | 7.904337 |
| 2 | 62.2 | 6.3 | 7.13 | 42.26 | 7.772429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.201 | 2.18 | 1.8044 / 39.58 | element 1 |
| 2 | -197.048 | 1.34 | air |  |
| 3 | -22.066 | 1 | 1.74 / 28.29 | element 2 |
| 4 | 13.982 | 5.43 | air |  |
| 5 | 50.582 | 2.2 | 1.66998 / 39.27 | element 3 |
| 6 | -14.554 | d6 | air |  |
| 7 | -27.378 | 1 | 1.78472 / 25.71 | element 4 |
| 8 | -142.25 | d8 | air | asphere |
| 9 | 75.1 | 2.3 | 1.49216 / 57.5 | element 5, asphere |
| 10 | 418.467 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.014 | 3.38E-06 | 8.68E-08 | -2.93E-10 |
| 9 | -0.955 | 1.29E-05 | -4.81E-08 | 4.87E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.4 | mm | 0.2 | printed | embodiment 1 in text.md |
| telephoto_ratio | front vertex to paraxial focus, divided by the focal length | position 2 | 1.167 |  | 0.006 | printed | embodiment 1 in text.md |
| f_g2 | focal length of the second group |  | -43.37 | mm | 0.173 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the stop stands between the negative lens and the last positive lens of the
  first group. Its exact place is not printed.
- The long focal length is printed 64.3 mm. The table gives 62.2 mm. The printed telephoto ratio of
  1.167 fits only this value, and the image stays in place at both ends, so the table is right.
- The exponents of the coefficients of surface 9 are printed in a different order from the other
  surfaces (-10, -4, -7). They are taken as -4, -7 and -10.
- The spaces 6 and 8 are printed one behind the other: 16.95 and 9.97 for the short end, 7.13 and
  42.26 for the long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
