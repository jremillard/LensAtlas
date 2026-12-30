# Telephoto lens, 18 elements, 390 mm, f/2.9

- lens: US12360340B2/example-1
- source: US12360340B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390
- f_number: 2.9
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nikon from a patent on telephoto lenses. It has 18 elements and 4 aspheric
surfaces. The focal length is 390 mm at f/2.9, with a half field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.771 | 9.45 | 1.5186 / 69.89 | element 1 |
| 2 | -1180.201 | 18.368 | air |  |
| 3 | 190.47 | 12.1 | 1.433837 / 95.16 | element 2 |
| 4 | 1088.433 | 88.972 | air |  |
| 5 | 121.568 | 12.85 | 1.433837 / 95.16 | element 3 |
| 6 | -317.679 | 1.75 | air |  |
| 7 | -279.152 | 2.6 | 1.737999 / 32.26 | element 4 |
| 8 | 211.486 | 38.05 | air |  |
| 9 | 226.884 | 7.3 | 1.66382 / 27.35 | element 5 |
| 10 | -226.482 | 0.3 | air |  |
| 11 | -382.831 | 1.9 | 1.749504 / 35.33 | element 6 |
| 12 | 64.198 | 8.35 | 1.437001 / 95.1 | element 7 |
| 13 | -3151.863 | 24 | air |  |
| 14 | 79.158 | 5.7 | 1.627496 / 59.24 | element 8 |
| 15 | 889.67 | 4 | air |  |
| 16 | 87.296 | 4.8 | 1.69895 / 30.13 | element 9 |
| 17 | -247.699 | 1.2 | 1.881003 / 40.14 | element 10 |
| 18 | 52.07 | 7.1 | air |  |
| 19 | infinity | 7.032 | air |  |
| 20 | -370.162 | 2.9 | 1.846663 / 23.78 | element 11 |
| 21 | -85.379 | 1.2 | 1.496997 / 81.61 | element 12 |
| 22 | 78.949 | 3.884 | air |  |
| 23 | -106.294 | 1.2 | 1.59319 / 67.9 | element 13 |
| 24 | 126.247 | 7.883 | air |  |
| 25 | 84.389 | 3 | 1.720467 / 34.71 | element 14 |
| 26 | -937.027 | 35.448 | air |  |
| 27 | 126.616 | 7.6 | 1.59551 / 39.21 | element 15 |
| 28 | -67.347 | 1.2 | 1.945944 / 17.98 | element 16 |
| 29 | -126.151 | 22.187 | air |  |
| 30 | 111.791 | 6.1 | 1.61266 / 44.46 | element 17, asphere |
| 31 | -126.654 | 9.374 | air | asphere |
| 32 | -69.987 | 1.2 | 2.001003 / 29.13 | element 18, asphere |
| 33 | 240.688 | 6.45 | air | asphere |
| 34 | infinity | 2 | 1.5168 / 63.88 | filter |
| 35 | infinity | 20.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 30 | -1.0945 | -3.7E-06 | 6.64E-10 | -4.66E-11 | 3.48E-14 | -1.08E-16 | -2.85E-20 | 4.77E-23 | 3.35E-26 |
| 31 | 1.8122 | -4.69E-06 | -1.35E-09 | -3.95E-11 | -1.64E-14 | 8.73E-17 | -6.66E-20 | -6.27E-23 | -2.46E-26 |
| 32 | 2 | -7.94E-06 | 9.42E-09 | 1.32E-11 | 2.48E-15 | 9.89E-17 | 4.73E-29 | 6.43E-32 | -3.53E-25 |
| 33 | -2 | -8.82E-06 | 1.08E-08 | 5.92E-12 | 4.61E-14 | -6.54E-17 | -3.08E-29 | -7.29E-32 | 3.36E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390 | mm | 1.56 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.005 | mm | 0.05 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the aspheric terms A4 to A20, but A4 is always zero and the numbers under A6, A8,
  ... are those of the 4th, 6th, ... order: only so do real rays come to a focus. They stand here
  one order lower than printed. The conic constant is the printed one minus 1, because the formula
  of the patent has 1 - K y^2/r^2.
- The table was read by an AI from the text of the patent and traced before it was taken.
