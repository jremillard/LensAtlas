# Telephoto lens with image stabilizer and diffractive surfaces, 295.3 mm, F/2.88

- lens: US6002519A/embodiment-4
- source: US6002519A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.3
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens for single-lens reflex cameras, by Minolta. One lens moves sideways to steady
the picture when the hand shakes. Two surfaces carry a fine diffractive pattern, so that the shift
gives no color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 585.75 nm, first order. At another wavelength λ the path is φ λ / 585.75. A
  negative C2 focuses. The patent numbers the terms C1 to C4. Here the number is the power of r.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.949 | 16 | 1.4952 / 79.74 | element 1 |
| 2 | -775.567 | 0.4 | air |  |
| 3 | 152.241 | 14 | 1.4952 / 79.74 | element 2 |
| 4 | -547.624 | 2 | air |  |
| 5 | -503.816 | 3.5 | 1.74 / 31.72 | element 3 |
| 6 | 365.548 | 78 | air |  |
| 7 | -90.446 | 1.7 | 1.66608 / 47.95 | element 4 |
| 8 | -345.999 | 3.365 | air |  |
| 9 | -1451.547 | 5.5 | 1.5168 / 64.2 | element 5 |
| 10 | -132.464 | 6 | air | diffractive |
| 11 | 1500.916 | 5.5 | 1.70055 / 30.11 | element 6 |
| 12 | -56.148 | 1.5 | 1.58913 / 61.11 | element 7 |
| 13 | 562.047 | 4 | air |  |
| 14 | -98.49 | 1.5 | 1.4914 / 57.82 | element 8, diffractive |
| 15 | 54.178 | 3 | air | asphere |
| 16 | 88.113 | 4.5 | 1.4914 / 57.82 | element 9, asphere |
| 17 | 114.665 | 10.252 | air |  |
| 18 | infinity | 1.6 | air | stop |
| 19 | 196.79 | 1.6 | 1.64769 / 33.88 | element 10 |
| 20 | 41.948 | 10 | 1.60311 / 60.74 | element 11 |
| 21 | -85.9 | 26.8 | air |  |
| 22 | infinity | 1.8 | 1.5168 / 64.2 | plane plate |
| 23 | infinity | 77.0629 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | -1.5946E-06 | -4.8192E-10 |
| 16 | 0 | -9.011E-07 | -2.0563E-10 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 10 | -3.438E-04 | 0 | 1.043E-11 | 0 |
| 14 | 4.356E-04 | 0 | -5.95E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.3 | mm | 1.18 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive terms: their sign was tested with the printed power of the diffractive surface (table
  6 of the patent, twice C1 with the opposite sign) and with the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
