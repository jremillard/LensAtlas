# Projection lens, 13 elements, 5.91 mm

- lens: US7423819B1/table-1
- source: US7423819B1
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.91
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Young Optics Inc. from the patent "Fixed-focus lens". It has 13 elements and 2
aspheric surfaces. The focal length is 5.91 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.156 | 5.43 | 1.49 / 57.44 | element 1, asphere |
| 2 | 25.17 | 6.63 | air | asphere |
| 3 | 39.466 | 3.39 | 1.76 / 40.1 | element 2 |
| 4 | 23.641 | 16.55 | air |  |
| 5 | -114.239 | 2.53 | 1.83 / 37.16 | element 3 |
| 6 | 28.205 | 76.75 | air |  |
| 7 | 89.823 | 6.1 | 1.65 / 33.79 | element 4 |
| 8 | -114.49 | 19.3 | air |  |
| 9 | 37.092 | 3.73 | 1.65 / 33.79 | element 5 |
| 10 | 84.105 | 19.16 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | 234.218 | 1.2 | 1.83 / 42.71 | element 6 |
| 13 | 16.066 | 8.17 | 1.5 / 81.55 | element 7 |
| 14 | -14.087 | 1.2 | 1.83 / 37.16 | element 8 |
| 15 | 5672.997 | 0.2 | air |  |
| 16 | 22.509 | 11.57 | 1.49 / 70.24 | element 9 |
| 17 | -24.653 | 0.2 | air |  |
| 18 | 104.44 | 7.81 | 1.49 / 70.24 | element 10 |
| 19 | -14.241 | 1.2 | 1.83 / 37.16 | element 11 |
| 20 | 27.562 | 7.51 | 1.5 / 81.55 | element 12 |
| 21 | -30.5 | 0.2 | air |  |
| 22 | 75.145 | 4.9 | 1.85 / 23.78 | element 13 |
| 23 | -52.804 | 25.99 | air |  |
| 24 | infinity | 1.05 | 1.52 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.381406 | 1.923978E-06 | -1.119817E-09 | 5.066682E-13 | -9.348261E-17 |
| 2 | -0.596964 | -2.469959E-06 | -5.289398E-09 | 1.430566E-12 | -7.72514E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.91 | mm | 0.0236 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07423819-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
- The Zemax file differs from the patent: index of surface 12: 1.83 here, 1.9225 there.
