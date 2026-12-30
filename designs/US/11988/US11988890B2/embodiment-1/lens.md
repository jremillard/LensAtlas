# Projection lens, 9 elements, 12.77 mm, f/1.7

- lens: US11988890B2/embodiment-1
- source: US11988890B2
- example: Embodiment 1 (fixed focus lens 1A), in text.md
- type: projection lens
- elements: 10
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

A projection lens by YOUNG OPTICS INC. from the patent "Fixed focus lens". It has 9 elements and
four aspheric surfaces. The focal length is 12.77 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 7.803.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.298 | 3.574 | 1.53 / 56.3 | element 1, asphere |
| 2 | 5.6 | 26.568 | air | asphere |
| 3 | -16.848 | 6.497 | 1.53 / 56.3 | element 2, asphere |
| 4 | -20.327 | 1.107 | air | asphere |
| 5 | 30.115 | 5.342 | 1.76 / 40.1 | element 3 |
| 6 | -116.073 | 14.307 | air |  |
| 7 | infinity | 3.476 | air | stop |
| 8 | 138.8 | 1.5 | 1.69 / 31.2 | element 4 |
| 9 | 20.949 | 2.053 | air |  |
| 10 | -539.096 | 6.417 | 1.5 / 81.6 | element 5 |
| 11 | -9.688 | 1.512 | 1.81 / 25.5 | element 6 |
| 12 | -23.489 | 2.03 | air |  |
| 13 | 75.955 | 2.074 | 1.62 / 36.3 | element 7 |
| 14 | 27.429 | 7.5 | 1.5 / 81.6 | element 8 |
| 15 | -21.356 | 0.171 | air |  |
| 16 | 45.616 | 4.209 | 1.85 / 23.8 | element 9 |
| 17 | -188.927 | 2.982 | air |  |
| 18 | infinity | 2 | 1.52 / 64.2 | glass plate |
| 19 | infinity | 3.2 | air |  |
| 20 | infinity | 16 | 1.73 / 28.3 | prism |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 1.1 | 1.51 / 61.2 | cover glass |
| 23 | infinity | 0.303 | air |  |
| 24 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.8121 | -2.861E-04 | 1.316E-06 | -4.388E-09 | 8.532E-12 | -8.013E-15 | 1.695E-18 |
| 2 | -1.828 | 1.927E-04 | -3.204E-06 | 3.805E-08 | -2.563E-10 | 9.129E-13 | -1.335E-15 |
| 3 | 0.01776 | 3.817E-05 | 1.85E-08 | 5.51E-10 | -4.154E-13 | 6.539E-15 | 0 |
| 4 | -0.3594 | 1.994E-05 | 3.314E-09 | 2.371E-10 | -4.038E-13 | 2.32E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.77 | mm | 0.31 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.3 % off the printed one
  and the image lies 85 micrometers from its printed place.
- The surface next to the stop and the plates are planes. The table prints no radius for them.
- The table counts from the screen to the light valve. The distance to the screen is not printed;
  the throw ratio is 1.224.
- The light valve has a half diagonal of 7.803 mm.
- Rays were traced from a screen at 2 m: up to 85 % of the field the blur is at most 5.8
  micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
