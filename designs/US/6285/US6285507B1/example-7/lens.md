# Scanner lens, 6 elements, 63.7 mm, f/4.6

- lens: US6285507B1/example-7
- source: US6285507B1
- example: Example 7, table 7, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 63.7
- f_number: 4.6
- magnification: -0.158
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 6
elements and 1 aspheric surface. The focal length is 63.7 mm at f/4.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 399.42 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.608 | 3.683 | 1.8226 / 32.2 | element 1 |
| 2 | 105.17 | 0.5 | air |  |
| 3 | 46.902 | 2.43 | 1.6384 / 31.7 | element 2 |
| 4 | 14.8 | 5.797 | air |  |
| 5 | infinity | 7.83 | air | stop |
| 6 | -15.905 | 1.5 | 1.7122 / 27.6 | element 3 |
| 7 | 354.686 | 0.5 | air |  |
| 8 | 229.133 | 5.26 | 1.7916 / 47 | element 4 |
| 9 | -21.738 | 33.245 | air |  |
| 10 | 175.77 | 9.88 | 1.493 / 58 | grooves in the other direction, see notes, element 5 |
| 11 | -45.391 | 5 | air | asphere |
| 12 | 259.737 | 3 | 1.493 / 58 | element 6 |
| 13 | infinity | 50.04065 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.2357E-06 | 4.383E-10 | 1.6834E-13 | 1.3722E-16 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 13 | -0.00012708 | -1.0878E-07 | 1.0185E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 63.7 | mm | 0.255 | printed | Example 7, table 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The diffractive surface 13 has straight grooves and bends the light in the y direction only (the
  long side of the sensor). φ(y) = C2 y² + C4 y⁴ + C6 y⁶; read r in the formula above as y. The
  printed focal length is the one in this direction.
- Surface 10 also has straight grooves, but they bend the light in the x direction only (the short
  side of the sensor): φ(x) = B1 x² + B2 x⁴ + B3 x⁶ with B1 = -9.3339e-05, B2 = 1.9085e-07, B3 =
  4.3747e-09 (mm). They are not in the table of the diffractive surfaces, because that table has no
  form for them. In the y direction they do nothing.
- The table was read by an AI from the text of the patent and traced before it was taken.
