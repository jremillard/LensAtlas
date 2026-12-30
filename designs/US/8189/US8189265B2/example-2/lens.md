# Telephoto lens with gradient glass, 16 elements, 294 mm, f/4.14

- lens: US8189265B2/example-2
- source: US8189265B2
- example: Numerical Example 2, table 2, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from the patent "Optical element having refractive index distribution and
optical apparatus". It has 16 elements. In two of them the index changes from the middle to the rim.
Such a part corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index in the gradient: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not
  change along the axis. N1 and N2 are Nr2 and Nr4 of the patent.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.83 | gradient 1 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 151.611 | 8.68 | 1.48749 / 70.2 | element 2 |
| 4 | -186.059 | 2 | gradient 2 |  |
| 5 | -180.567 | 0.15 | air | asphere |
| 6 | 107.28 | 6.34 | 1.48749 / 70.2 | element 4 |
| 7 | 569.99 | 7.91 | air |  |
| 8 | -204.577 | 3.4 | 1.85026 / 32.3 | element 5 |
| 9 | 403.377 | 1.11 | air |  |
| 10 | 67.565 | 7.88 | 1.48749 / 70.2 | element 6 |
| 11 | 503.354 | 12.32 | air |  |
| 12 | 51.88 | 3 | 1.67003 / 47.2 | element 7 |
| 13 | 39.579 | 10.27 | air |  |
| 14 | infinity | 4 | air | stop |
| 15 | 186.289 | 4 | 1.75520 / 27.5 | element 8 |
| 16 | -102.544 | 2 | 1.88300 / 40.8 | element 9 |
| 17 | 81.708 | 28.25 | air |  |
| 18 | 141.821 | 2.35 | 1.80809 / 22.8 | element 10 |
| 19 | 33.233 | 6.77 | 1.63930 / 44.9 | element 11 |
| 20 | -74.88 | 0.15 | air |  |
| 21 | 64.467 | 6.8 | 1.85026 / 32.3 | element 12 |
| 22 | -51.309 | 2.21 | 1.73400 / 51.5 | element 13 |
| 23 | 27.021 | 6.97 | air |  |
| 24 | -35.482 | 1.5 | 1.62041 / 60.3 | element 14 |
| 25 | -5499.714 | 2.04 | air |  |
| 26 | 57.92 | 7 | 1.56732 / 42.8 | element 15 |
| 27 | -28.967 | 2.8 | 1.88300 / 40.8 | element 16 |
| 28 | -55.832 | 83.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.0036672 | -7.9527E-11 | -7.7244E-14 | 2.5256E-16 | -5.2268E-20 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.63555 | 8.1409E-06 | -2.0083E-11 |
| 1 | 0.4358 | 1.67532 | 1.1152E-05 | -3.6686E-11 |
| 1 | 0.4861 | 1.65604 | 1.0214E-05 | -3.1159E-11 |
| 1 | 0.5461 | 1.64203 | 9.0136E-06 | -2.4500E-11 |
| 1 | 0.6563 | 1.62807 | 6.5273E-06 | -1.2992E-11 |
| 2 | 0.5876 | 1.55324 | -2.2918E-05 | -1.7367E-10 |
| 2 | 0.4358 | 1.57249 | -2.7862E-05 | -2.5493E-10 |
| 2 | 0.4861 | 1.56326 | -2.5129E-05 | -2.0797E-10 |
| 2 | 0.5461 | 1.55650 | -2.3564E-05 | -1.8335E-10 |
| 2 | 0.6563 | 1.54936 | -2.2218E-05 | -1.6351E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 0.441 | printed | Numerical Example 2, table 2 in text.md |
| bf | paraxial image distance |  | 83.12 | mm | 0.15 | printed | Numerical Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
