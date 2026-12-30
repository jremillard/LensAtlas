# Projection lens, 10 elements, 12.77 mm, f/1.7

- lens: US11988890B2/embodiment-3
- source: US11988890B2
- example: Embodiment 3 (fixed focus lens 1C), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.77
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by YOUNG OPTICS INC. from the patent "Fixed focus lens". It has 10 elements and
four aspheric surfaces. The focal length is 12.77 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 7.803.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.92 | 3.757 | 1.53 / 56.3 | element 1, asphere |
| 2 | 7.97 | 17.79 | air | asphere |
| 3 | -10.66 | 4.448 | 1.53 / 56.3 | element 2, asphere |
| 4 | -23.24 | 0.15 | air | asphere |
| 5 | 157.67 | 4.438 | 1.76 / 27.5 | element 3 |
| 6 | -44.64 | 12.757 | air |  |
| 7 | 28.34 | 5.041 | 1.74 / 44.8 | element 4 |
| 8 | -198.66 | 11.903 | air |  |
| 9 | infinity | 0.931 | air | stop |
| 10 | 31.14 | 1.5 | 1.85 / 23.8 | element 5 |
| 11 | 14.21 | 2.357 | air |  |
| 12 | 69.62 | 5.318 | 1.5 / 81.5 | element 6 |
| 13 | -9.41 | 1 | 1.76 / 26.5 | element 7 |
| 14 | 151.71 | 0.519 | air |  |
| 15 | 42.59 | 1.461 | 1.72 / 29.5 | element 8 |
| 16 | 19.08 | 8.228 | 1.62 / 60.3 | element 9 |
| 17 | -19.08 | 2.499 | air |  |
| 18 | 35.33 | 4.206 | 1.92 / 18.9 | element 10 |
| 19 | -170.81 | 1.613 | air |  |
| 20 | infinity | 2 | 1.52 / 64.2 | glass plate |
| 21 | infinity | 4 | air |  |
| 22 | infinity | 16 | 1.73 / 28.3 | prism |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 1.1 | 1.51 / 61.2 | cover glass |
| 25 | infinity | 0.303 | air |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.608 | -1.464E-04 | 9.184E-07 | -3.99E-09 | 1.154E-11 | -1.992E-14 | 1.502E-17 |
| 2 | -2.046 | 8.164E-05 | -5.372E-07 | 1.087E-08 | -9.903E-11 | 5.091E-13 | -1.12E-15 |
| 3 | -0.5253 | 1.318E-04 | -1.305E-08 | 8.832E-10 | -5.757E-12 | 1.889E-14 | 0 |
| 4 | -2.555 | 7.618E-05 | -6.011E-08 | 1.538E-10 | -2.545E-12 | 7.471E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.77 | mm | 0.31 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 2.3 % off the printed one
  and the image lies 34 micrometers from its printed place.
- The surface next to the stop and the plates are planes. The table prints no radius for them.
- The table counts from the screen to the light valve. The distance to the screen is not printed;
  the throw ratio is 1.224.
- The light valve has a half diagonal of 7.803 mm.
- Rays were traced from a screen at 2 m: up to 85 % of the field the blur is at most 13 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
