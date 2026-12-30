# Projection zoom lens, 12 elements, 13 to 15.8 mm, f/2.56 to 3.35

- lens: US9746652B2/example-12
- source: US9746652B2
- example: Example 12, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 15.8
- f_number: 2.56 to 3.35
- half_field_deg: 42 to 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection lens and image display device". It has
12 elements with 4 aspheric surfaces. The focal length is 13 to 15.8 mm at f/2.56 to 3.35, with a
half field of 42 to 36.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.56 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d15 | d20 | d27 | d29 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.56 | 42 | 1.53 | 3.53 | 3.65 | 0.9 | 32 | 1.161589 | 1600 |
| 2 | not given | not given | not given | 1.5 | 2.08 | 2.53 | 1.18 | 34.32 | 1.299379 | 1600 |
| 3 | 15.8 | 3.35 | 36.7 | 1.58 | 1.09 | 0.8 | 1.41 | 36.74 | 1.500569 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.431 | 2.3 | 1.804 / 46.6 |  |
| 2 | 32.999 | 4 | air |  |
| 3 | -76.034 | 4 | 1.53111 / 56.0 | asphere |
| 4 | 114.794 | 15.1 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 43 | 1.5168 / 64.2 | plane plate |
| 7 | infinity | 2.13 | air |  |
| 8 | 179.752 | 3.47 | 1.84666 / 23.8 |  |
| 9 | -91.418 | d9 | air |  |
| 10 | -48.291 | 1.6 | 1.43875 / 94.9 |  |
| 11 | 19.317 | 7.32 | air |  |
| 12 | 176.846 | 6 | 1.834 / 37.3 |  |
| 13 | 52.309 | d13 | air |  |
| 14 | 29.101 | 4.19 | 1.72 / 46.0 |  |
| 15 | 84.911 | d15 | air |  |
| 16 | 36.651 | 3.17 | 1.697 / 48.5 |  |
| 17 | 142.042 | 0.3 | air |  |
| 18 | 15.555 | 5.19 | 1.497 / 81.5 |  |
| 19 | -312.383 | 0.3 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 102.077 | 1.6 | 1.834 / 37.3 |  |
| 22 | 9.596 | 5.1 | 1.48749 / 70.4 |  |
| 23 | -447.319 | 3.17 | air |  |
| 24 | -12.654 | 2.93 | 1.8 / 29.8 |  |
| 25 | -16.937 | 0.3 | air |  |
| 26 | 75.062 | 3.9 | 1.48749 / 70.4 | asphere |
| 27 | -26.904 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.41056E-05 | -2.00679E-07 | 2.56351E-10 | 4.33244E-14 | -4.72205E-16 | 4.51967E-19 | -1.23302E-22 |
| 4 | 0 | 8.77272E-05 | -1.48849E-07 | -6.3458E-11 | 6.43428E-13 | 8.98724E-16 | -5.1397E-18 | 4.79525E-21 |
| 26 | 0 | 9.25126E-07 | -1.02093E-07 | 1.51338E-09 | -7.91027E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.68281E-05 | -1.55443E-07 | 2.03654E-09 | -1.20687E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.65 | printed | Tables 46 to 49 |
| f_3 | focal length | position 3 | 15.8 | mm | 0.79 | printed | Tables 46 to 49 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Example 14 is the same lens; only the lenses that move to focus differ.
- The formula printed for the aspheres is not the usual one: with k = 0 it would give a parabola.
  Rays come together only when k = 0 is taken as a sphere, so that is done here.
- The block of glass of 43 to 47 mm is a right-angle prism that folds the light; it is unfolded
  here.
- The space 5 is given for an 80 inch screen (0; 1.44 or 1.47 for 40 inch, about -1 for 300 inch).
  The screen distance is not printed; 1600 is taken, as in the other examples with an 80 inch
  screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
