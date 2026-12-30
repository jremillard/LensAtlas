# Projection zoom lens, 12 elements, 13.1 to 15.8 mm, f/2.56 to 3.35

- lens: US9746652B2/example-11
- source: US9746652B2
- example: Example 11, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.1 to 15.8
- f_number: 2.56 to 3.35
- half_field_deg: 42 to 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection lens and image display device". It has
12 elements with 4 aspheric surfaces. The focal length is 13.1 to 15.8 mm at f/2.56 to 3.35, with a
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
| 1 | 13.1 | 2.56 | 42 | 2.36 | 3.71 | 3.62 | 0.87 | 32 | 1.025442 | 1600 |
| 2 | not given | not given | not given | 2.37 | 2.1 | 2.58 | 1.16 | 34.34 | 1.134397 | 1600 |
| 3 | 15.8 | 3.35 | 36.7 | 2.7 | 0.97 | 0.8 | 1.42 | 36.67 | 1.326513 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.654 | 2.3 | 1.804 / 46.6 |  |
| 2 | 33.371 | 9 | air |  |
| 3 | -66.811 | 4 | 1.53111 / 56.0 | asphere |
| 4 | 157.587 | 13.63 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 43 | 1.5168 / 64.2 | plane plate |
| 7 | infinity | 0.48 | air |  |
| 8 | 140.647 | 3.32 | 1.84666 / 23.8 |  |
| 9 | -139.753 | d9 | air |  |
| 10 | -77.51 | 1.6 | 1.43875 / 94.9 |  |
| 11 | 17.613 | 7.38 | air |  |
| 12 | 421.247 | 5.62 | 1.78125 / 47.3 |  |
| 13 | 64.368 | d13 | air |  |
| 14 | 30.382 | 6 | 1.72 / 46.0 |  |
| 15 | 126.529 | d15 | air |  |
| 16 | 36.148 | 2.87 | 1.697 / 48.5 |  |
| 17 | 87.275 | 0.4 | air |  |
| 18 | 15.197 | 5.16 | 1.497 / 81.5 |  |
| 19 | -206.418 | 0.3 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 94.491 | 1.6 | 1.834 / 37.3 |  |
| 22 | 9.395 | 4.99 | 1.48749 / 70.4 |  |
| 23 | 930.351 | 3.25 | air |  |
| 24 | -11.887 | 2.34 | 1.8 / 29.8 |  |
| 25 | -15.483 | 0.63 | air |  |
| 26 | 89.41 | 3.75 | 1.48749 / 70.4 | asphere |
| 27 | -25.352 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.3734E-05 | -2.0112E-07 | 2.5696E-10 | 4.2186E-14 | -4.7473E-16 | 4.5023E-19 | -1.1939E-22 |
| 4 | 0 | 8.5222E-05 | -1.4552E-07 | -7.15E-11 | 6.2871E-13 | 8.944E-16 | -5.1031E-18 | 4.752E-21 |
| 26 | 0 | 4.1993E-06 | -6.687E-08 | 1.6644E-09 | -1.1364E-11 | 0 | 0 | 0 |
| 27 | 0 | 1.9827E-05 | -1.0811E-07 | 2.2224E-09 | -1.5761E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.1 | mm | 0.655 | printed | Tables 41 to 44 |
| f_3 | focal length | position 3 | 15.8 | mm | 0.79 | printed | Tables 41 to 44 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Example 13 is the same lens; only the lenses that move to focus differ.
- The formula printed for the aspheres is not the usual one: with k = 0 it would give a parabola.
  Rays come together only when k = 0 is taken as a sphere, so that is done here.
- The block of glass of 43 to 47 mm is a right-angle prism that folds the light; it is unfolded
  here.
- The space 5 is given for an 80 inch screen (0; 1.44 or 1.47 for 40 inch, about -1 for 300 inch).
  The screen distance is not printed; 1600 is taken, as in the other examples with an 80 inch
  screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
