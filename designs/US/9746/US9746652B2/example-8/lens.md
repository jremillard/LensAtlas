# Projection zoom lens, 14 elements, 12.8 to 16.5 mm, f/2.56 to 3.35

- lens: US9746652B2/example-8
- source: US9746652B2
- example: Example 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 12.8 to 16.5
- f_number: 2.56 to 3.35
- half_field_deg: 42.4 to 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection lens and image display device". It has
14 elements with 4 aspheric surfaces. The focal length is 12.8 to 16.5 mm at f/2.56 to 3.35, with a
half field of 42.4 to 35.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.56 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d18 | d23 | d30 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.8 | 2.56 | 42.4 | 4.72 | 6.28 | 6.7 | 0.89 | 33.6 | 0.08569617 | 1600 |
| 2 | not given | not given | not given | 5.04 | 3.44 | 5.91 | 1.3 | 36.51 | 0.03525841 | 1600 |
| 3 | 16.5 | 3.35 | 35.5 | 5.24 | 1.09 | 3.75 | 1.76 | 40.35 | -0.01069057 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.313 | 2.3 | 1.804 / 46.6 |  |
| 2 | 34.946 | 9 | air |  |
| 3 | -30.796 | 4.97 | 1.53111 / 56.0 | asphere |
| 4 | -45.73 | 7.72 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 46 | 1.5168 / 64.2 | plane plate |
| 7 | infinity | 0.3 | air |  |
| 8 | 446.731 | 2 | 1.84666 / 23.8 |  |
| 9 | 42.123 | d9 | air |  |
| 10 | -482.956 | 6.36 | 1.8061 / 40.9 |  |
| 11 | -29.627 | 2.84 | air |  |
| 12 | -35.487 | 1.5 | 1.43875 / 94.9 |  |
| 13 | 20.948 | 3.94 | air |  |
| 14 | 143.037 | 7.27 | 1.64769 / 33.8 |  |
| 15 | -16.169 | 1.8 | 1.7725 / 49.6 |  |
| 16 | 612.359 | d16 | air |  |
| 17 | 36.151 | 6 | 1.72 / 46.0 |  |
| 18 | 97.309 | d18 | air |  |
| 19 | 29.484 | 3.73 | 1.697 / 48.5 |  |
| 20 | 87.998 | 4.78 | air |  |
| 21 | 17.278 | 5.29 | 1.497 / 81.5 |  |
| 22 | -298.945 | 0.3 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 112.122 | 1.5 | 1.834 / 37.3 |  |
| 25 | 9.988 | 5.54 | 1.48749 / 70.4 |  |
| 26 | -113.311 | 3.05 | air |  |
| 27 | -13.173 | 1.6 | 1.8 / 29.8 |  |
| 28 | -21.874 | 0.3 | air |  |
| 29 | -292.846 | 4.37 | 1.48749 / 70.4 | asphere |
| 30 | -16.774 | d30 | air | asphere |
| 31 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.71463E-05 | -1.79058E-07 | 2.66269E-10 | 2.73554E-14 | -4.96654E-16 | 4.47504E-19 | -7.19761E-23 |
| 4 | 0 | 6.27771E-05 | -9.06057E-08 | -1.20256E-10 | 6.07468E-13 | 9.42548E-16 | -5.03098E-18 | 4.67687E-21 |
| 29 | 0 | 9.12044E-07 | 5.93077E-08 | 1.81951E-09 | -1.54158E-12 | 0 | 0 | 0 |
| 30 | 0 | 1.71924E-05 | 4.8552E-08 | 9.3188E-10 | 4.09439E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.8 | mm | 0.64 | printed | Tables 29 to 31 |
| f_3 | focal length | position 3 | 16.5 | mm | 0.825 | printed | Tables 29 to 31 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Example 10 has the same table. Examples 2 and 5 are this lens at the wide end, with thicknesses
  rounded to 0.1.
- The formula printed for the aspheres is not the usual one: with k = 0 it would give a parabola.
  Rays come together only when k = 0 is taken as a sphere, so that is done here.
- The block of glass of 43 to 47 mm is a right-angle prism that folds the light; it is unfolded
  here.
- The patent focuses the lens at the wide end for screen distances of 773, 1600 and 5971. The space
  5 of 0 belongs to 1600.
- The table was read by an AI from the text of the patent and traced before it was taken.
