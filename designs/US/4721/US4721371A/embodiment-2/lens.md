# Zoom lens, 5 elements, 41.5 to 62.4 mm, f/5.6 to 6.3

- lens: US4721371A/embodiment-2
- source: US4721371A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41.5 to 62.4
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
| 1 | 41.5 | 5.6 | 17.02 | 9.97 | 7.996537 |
| 2 | 62.4 | 6.3 | 7.14 | 42.36 | 8.007318 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.357 | 2.18 | 1.8044 / 39.58 | element 1 |
| 2 | -192.648 | 1.34 | air |  |
| 3 | -22 | 1 | 1.74 / 28.29 | element 2 |
| 4 | 14.039 | 5.43 | air |  |
| 5 | 50.121 | 2.2 | 1.66998 / 39.27 | element 3 |
| 6 | -14.582 | d6 | air |  |
| 7 | -28.13 | 1 | 1.78472 / 25.71 | element 4 |
| 8 | -161.55 | d8 | air | asphere |
| 9 | 61.784 | 2.3 | 1.49216 / 57.5 | element 5 |
| 10 | 170.461 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.04 | 4.65E-06 | 8.98E-08 | -3.14E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.5 | mm | 0.2 | printed | embodiment 2 in text.md |
| telephoto_ratio | front vertex to paraxial focus, divided by the focal length | position 2 | 1.169 |  | 0.006 | printed | embodiment 2 in text.md |
| f_g2 | focal length of the second group |  | -43.55 | mm | 0.174 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the stop stands between the negative lens and the last positive lens of the
  first group. Its exact place is not printed.
- The long focal length is printed 64.3 mm. The table gives 62.4 mm. The printed telephoto ratio of
  1.169 fits only this value, and the image stays in place at both ends, so the table is right.
- The index of element 4 is printed 1.79472 here and 1.78472 in embodiment 1, with the same Abbe
  number 25.71. The glass is 1.78472, and with it the short focal length fits.
- The spaces are printed crosswise. 17.02 and 9.97 belong to the short end, 7.14 and 42.36 to the
  long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
