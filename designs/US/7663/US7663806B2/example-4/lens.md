# Projection lens, 16 elements, focal length 1

- lens: US7663806B2/example-4
- source: US7663806B2
- example: Table 4 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 59.5 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 149.896 from surface 1.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 59.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.029 | 1.081 | 1.491 / 57.6 | element 1, asphere |
| 2 | 215.476 | 1.713 | air | asphere |
| 3 | 8.717 | 0.463 | 1.713 / 53.9 | element 2 |
| 4 | 4.576 | 1.484 | air |  |
| 5 | 6.693 | 0.463 | 1.773 / 49.6 | element 3 |
| 6 | 2.913 | 1.303 | air |  |
| 7 | -35.88 | 0.386 | 1.805 / 25.4 | element 4 |
| 8 | 3.675 | 2.619 | air |  |
| 9 | 9.82 | 0.926 | 1.773 / 49.6 | element 5 |
| 10 | 3.316 | 1.405 | 1.699 / 30.1 | element 6 |
| 11 | -21.61 | 1.467 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 5.857 | 0.939 | 1.847 / 23.8 | element 7 |
| 14 | -9.096 | 0.022 | air |  |
| 15 | -7.959 | 0.772 | 1.834 / 37.2 | element 8 |
| 16 | 2.265 | 0.903 | 1.532 / 48.8 | element 9 |
| 17 | 18.476 | 0.046 | air |  |
| 18 | 4.729 | 1.121 | 1.487 / 70.4 | element 10 |
| 19 | -4.448 | 0.062 | air |  |
| 20 | -7.615 | 0.463 | 1.51 / 56.2 | element 11, asphere |
| 21 | -11.452 | 0.046 | air | asphere |
| 22 | 27.975 | 0.193 | 1.773 / 49.6 | element 12 |
| 23 | 3.155 | 1.479 | 1.497 / 81.6 | element 13 |
| 24 | -4.903 | 0.046 | air |  |
| 25 | -11.73 | 0.201 | 1.805 / 25.4 | element 14 |
| 26 | 4.566 | 1.291 | 1.497 / 81.6 | element 15 |
| 27 | -6.325 | 0.046 | air |  |
| 28 | 7.147 | 1.275 | 1.497 / 81.6 | element 16 |
| 29 | -5.961 | 1.402 | air |  |
| 30 | infinity | 3.86 | 1.517 / 64.2 | glass block or cover glass |
| 31 | infinity | 0.004094911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 6.553E-03 | 3.999E-03 | -7.848E-04 | 2.532E-06 | 1.285E-05 | -8.092E-07 | -6.847E-08 | 4.364E-09 | 6.097E-10 | -4.396E-11 |
| 2 | -3.798 | 5.776E-03 | 3.456E-03 | -6.593E-04 | 8.928E-06 | 2.352E-06 | -1.733E-07 | 4.866E-08 | -4.797E-11 | -7.716E-10 | 4.272E-11 |
| 20 | 0 | 0 | -6.4E-03 | 7.957E-03 | -1.635E-03 | -3.244E-03 | 3.729E-03 | -1.867E-03 | 4.019E-04 | 0 | 0 |
| 21 | 0 | 0 | -3.432E-03 | 1.097E-02 | -7.769E-03 | 8.899E-04 | 2.803E-03 | -2.141E-03 | 4.976E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The table was read by an AI from the text of the patent and traced before it was taken.
