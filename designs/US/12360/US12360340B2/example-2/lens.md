# Telephoto lens, 18 elements, 588 mm, f/4.09

- lens: US12360340B2/example-2
- source: US12360340B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.09
- half_field_deg: 2.07
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nikon from a patent on telephoto lenses. It has 18 elements and 4 aspheric
surfaces. The focal length is 588 mm at f/4.09, with a half field of 2.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.082 | 10.293 | 1.5186 / 69.89 | element 1 |
| 2 | 2767.474 | 70 | air |  |
| 3 | 250 | 11.741 | 1.433837 / 95.16 | element 2 |
| 4 | -2625.391 | 76.022 | air |  |
| 5 | 117.178 | 13.094 | 1.433837 / 95.16 | element 3 |
| 6 | -358.058 | 0.243 | air |  |
| 7 | -326.721 | 2.6 | 1.737999 / 32.26 | element 4 |
| 8 | 219.472 | 44.906 | air |  |
| 9 | 136.873 | 7.129 | 1.66382 / 27.35 | element 5 |
| 10 | -279.195 | 0.1 | air |  |
| 11 | -417.537 | 1.9 | 1.800999 / 34.97 | element 6 |
| 12 | 57.256 | 8.73 | 1.437001 / 95.1 | element 7 |
| 13 | 422.344 | 31.468 | air |  |
| 14 | 75.383 | 6.241 | 1.51823 / 58.82 | element 8 |
| 15 | -1118.853 | 4.1 | air |  |
| 16 | 121.757 | 1.2 | 1.49782 / 82.57 | element 9 |
| 17 | 42.268 | 8.586 | air |  |
| 18 | infinity | 6.5 | air |  |
| 19 | 153.272 | 5.178 | 1.80809 / 22.74 | element 10 |
| 20 | -85.972 | 1.2 | 1.7725 / 49.62 | element 11 |
| 21 | 74.81 | 3.582 | air |  |
| 22 | -107.276 | 1.2 | 1.816 / 46.59 | element 12 |
| 23 | 255.014 | 4.5 | air |  |
| 24 | 45.618 | 4.111 | 1.69895 / 30.13 | element 13 |
| 25 | 130.848 | 35.282 | air |  |
| 26 | 102.108 | 7.814 | 1.69895 / 30.13 | element 14 |
| 27 | -26.6 | 1.26 | 1.92286 / 20.88 | element 15 |
| 28 | 212.812 | 0.46 | air |  |
| 29 | 50.919 | 10 | 1.64769 / 33.72 | element 16, asphere |
| 30 | -30.632 | 0.1 | air | asphere |
| 31 | -43.062 | 1.2 | 1.59319 / 67.9 | element 17 |
| 32 | 52.042 | 50.049 | air |  |
| 33 | -119.867 | 3.013 | 1.8485 / 43.79 | element 18, asphere |
| 34 | 221837.78 | 6 | air | asphere |
| 35 | infinity | 2 | 1.5168 / 64.13 | filter |
| 36 | infinity | 14.5 | air |  |
| 37 | infinity | 1.6 | 1.5168 / 64.13 | filter |
| 38 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | -4.5347 | 3.84E-06 | 6.41E-10 | -3.33E-12 | 1.1E-14 |
| 30 | 0.24 | 8.39E-06 | 4.06E-09 | -3.49E-12 | 1.88E-14 |
| 33 | 22.2 | 6.44E-06 | 2.4E-08 | -6.37E-11 | 5.19E-14 |
| 34 | -2.27e+29 | 2.46E-06 | 2.5E-08 | -5.95E-11 | 3.75E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the aspheric terms A4 to A20, but A4 is always zero and the numbers under A6, A8,
  ... are those of the 4th, 6th, ... order: only so do real rays come to a focus. They stand here
  one order lower than printed. The conic constant is the printed one minus 1, because the formula
  of the patent has 1 - K y^2/r^2.
- The table was read by an AI from the text of the patent and traced before it was taken.
