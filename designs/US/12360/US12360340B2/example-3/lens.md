# Telephoto lens, 23 elements, 581.97 mm, f/8.06

- lens: US12360340B2/example-3
- source: US12360340B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 23
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 581.97
- f_number: 8.06
- half_field_deg: 2.085
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nikon from a patent on telephoto lenses. It has 23 elements and 2 aspheric
surfaces. The focal length is 581.97 mm at f/8.06, with a half field of 2.085 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.085 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.048 | 7.53 | 1.5186 / 69.89 | element 1 |
| 2 | 975.941 | 0.6 | air |  |
| 3 | 93.756 | 8.246 | 1.5186 / 69.89 | element 2 |
| 4 | 332.255 | 9.686 | air |  |
| 5 | 136.607 | 4.312 | 1.5168 / 64.13 | element 3 |
| 6 | 120.104 | 0.3 | 1.5283 / 36.18 | element 4 |
| 7 | 119.767 | 0.2 | 1.5489 / 51.3 | element 5 |
| 8 | 120.755 | 41.847 | air |  |
| 9 | 88.622 | 5.436 | 1.5186 / 69.89 | element 6 |
| 10 | -416.992 | 2 | 1.90366 / 31.27 | element 7 |
| 11 | 41.602 | 5.323 | air |  |
| 12 | 42.525 | 5.649 | 1.5186 / 69.89 | element 8 |
| 13 | 143.662 | 14.506 | air |  |
| 14 | 47.751 | 2 | 1.90366 / 31.27 | element 9 |
| 15 | 28.892 | 4.794 | 1.66382 / 27.35 | element 10 |
| 16 | 112.282 | 11.734 | air |  |
| 17 | infinity | 2.053 | air |  |
| 18 | -1154.419 | 1.2 | 1.48749 / 70.32 | element 11 |
| 19 | 62.576 | 31.136 | air |  |
| 20 | 310.3 | 1.2 | 2.00069 / 25.46 | element 12 |
| 21 | 26.935 | 3.449 | 1.60342 / 38.03 | element 13 |
| 22 | -47.327 | 1.5 | air |  |
| 23 | 48.394 | 3.086 | 1.6727 / 32.18 | element 14 |
| 24 | -44.128 | 1.1 | 1.49782 / 82.57 | element 15 |
| 25 | 26.495 | 2.41 | air |  |
| 26 | -53.275 | 1.1 | 1.6968 / 55.52 | element 16 |
| 27 | 43.809 | 1.5 | air |  |
| 28 | 24.114 | 4.701 | 1.60342 / 38.03 | element 17 |
| 29 | -25.443 | 1.2 | 1.49782 / 82.57 | element 18 |
| 30 | 29.757 | 8.994 | air |  |
| 31 | 27.24 | 5.426 | 1.60342 / 38.03 | element 19 |
| 32 | -31.131 | 1.2 | 1.7725 / 49.62 | element 20 |
| 33 | 19.933 | 0.1 | air |  |
| 34 | 20.086 | 7.524 | 1.60342 / 38.03 | element 21 |
| 35 | -18.471 | 1.2 | 1.92286 / 20.88 | element 22 |
| 36 | -83.172 | 44.826 | air |  |
| 37 | -82.638 | 4 | 1.5168 / 64.13 | element 23, asphere |
| 38 | -100 | 16.167 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 37 | 0 | 2.01E-05 | 0 | 0 | 0 |
| 38 | -4.4854 | 1.93E-05 | -8.37E-09 | 7.4E-11 | -1.81E-13 |

| surface | C2 | C4 |
|---|---|---|
| 7 | -3.59E-05 | -9.39E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 581.97 | mm | 2.33 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.167 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the aspheric terms A4 to A20, but A4 is always zero and the numbers under A6, A8,
  ... are those of the 4th, 6th, ... order: only so do real rays come to a focus. They stand here
  one order lower than printed. The conic constant is the printed one minus 1, because the formula
  of the patent has 1 - K y^2/r^2.
- At the edge of the field the rays do not meet well (0.4 mm). With an A10 of surface 38 near
  -1.0E-13 (printed -1.81E-13) they would. The number is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
