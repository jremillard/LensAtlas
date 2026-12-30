# Projection zoom lens, 14 elements, 13 to 15.8 mm, f/2.56 to 3.34

- lens: US9746652B2/example-9
- source: US9746652B2
- example: Example 9, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 15.8
- f_number: 2.56 to 3.34
- half_field_deg: 42.1 to 36.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection lens and image display device". It has
14 elements with 4 aspheric surfaces. The focal length is 13 to 15.8 mm at f/2.56 to 3.34, with a
half field of 42.1 to 36.6 degrees. The table gives 3 positions.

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
| 1 | 13 | 2.56 | 42.1 | 4.23 | 6.09 | 3.47 | 0.81 | 33.51 | 0.08505673 | 1600 |
| 2 | not given | not given | not given | 4.67 | 3.22 | 2.81 | 1.3 | 36.11 | 0.05210193 | 1600 |
| 3 | 15.8 | 3.34 | 36.6 | 4.97 | 1.18 | 1.52 | 1.75 | 38.7 | -0.03820789 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.168 | 2.3 | 1.7725 / 49.6 |  |
| 2 | 34.808 | 9 | air |  |
| 3 | -30.286 | 4.87 | 1.53111 / 56.0 | asphere |
| 4 | -44.666 | 7.18 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 47 | 1.5168 / 64.2 | plane plate |
| 7 | infinity | 0.3 | air |  |
| 8 | 2954.025 | 2 | 1.84666 / 23.8 |  |
| 9 | 38.195 | d9 | air |  |
| 10 | 624.572 | 6.42 | 1.8061 / 40.9 |  |
| 11 | -28.587 | 0.31 | air |  |
| 12 | -41.1 | 1.5 | 1.43875 / 94.9 |  |
| 13 | 19.561 | 5.41 | air |  |
| 14 | 195.115 | 7.46 | 1.64769 / 33.8 |  |
| 15 | -16.305 | 1.8 | 1.7725 / 49.6 |  |
| 16 | 811.486 | d16 | air |  |
| 17 | 34.101 | 6 | 1.72 / 46.0 |  |
| 18 | 95.121 | d18 | air |  |
| 19 | 36.482 | 3.35 | 1.7432 / 49.3 |  |
| 20 | 96.32 | 8.34 | air |  |
| 21 | 16.493 | 5.3 | 1.497 / 81.5 |  |
| 22 | -501.786 | 0.3 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 82.18 | 1.5 | 1.834 / 37.3 |  |
| 25 | 9.857 | 5.47 | 1.48749 / 70.4 |  |
| 26 | -166.384 | 3.27 | air |  |
| 27 | -12.448 | 1.6 | 1.8 / 29.8 |  |
| 28 | -19.846 | 0.3 | air |  |
| 29 | -192.595 | 4.45 | 1.48749 / 70.4 | asphere |
| 30 | -15.885 | d30 | air | asphere |
| 31 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.7197E-05 | -1.7942E-07 | 2.66E-10 | 2.7452E-14 | -4.9556E-16 | 4.4787E-19 | -7.4039E-23 |
| 4 | 0 | 6.3092E-05 | -9.257E-08 | -1.2137E-10 | 6.0835E-13 | 9.5254E-16 | -5.0351E-18 | 4.6461E-21 |
| 29 | 0 | 3.5943E-06 | 3.3927E-08 | 1.4678E-09 | -3.5727E-12 | 0 | 0 | 0 |
| 30 | 0 | 1.9425E-05 | 5.0128E-08 | 6.5811E-10 | 1.7683E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.65 | printed | Tables 33 to 35 |
| f_3 | focal length | position 3 | 15.8 | mm | 0.79 | printed | Tables 33 to 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Examples 3 and 6 are this lens at the wide end, with thicknesses rounded to 0.1.
- The formula printed for the aspheres is not the usual one: with k = 0 it would give a parabola.
  Rays come together only when k = 0 is taken as a sphere, so that is done here.
- The block of glass of 43 to 47 mm is a right-angle prism that folds the light; it is unfolded
  here.
- The patent focuses the lens at the wide end for screen distances of 965, 1600 and 6208. The space
  5 of 0 belongs to 1600.
- The table was read by an AI from the text of the patent and traced before it was taken.
