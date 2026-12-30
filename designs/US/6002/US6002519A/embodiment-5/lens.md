# Telephoto zoom with image stabilizer and diffractive surface, 102.5 to 291.7 mm, embodiment 5

- lens: US6002519A/embodiment-5
- source: US6002519A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 102.5 to 291.7
- f_number: 4.6 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto zoom for single-lens reflex cameras, by Minolta. One lens moves sideways to steady the
picture when the hand shakes. Two surfaces carry a fine diffractive pattern, so that the shift gives
no color fringes.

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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | 5 | 41.25 | 20.81 | 34.9984 |
| 2 | 291.7 | 5.8 | 64.097 | 1.971 | 0.992 | 94.0997 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.273 | 2 | 1.6815 / 36.64 | element 1 |
| 2 | 68.375 | 0.1 | air |  |
| 3 | 68.375 | 7.8 | 1.4931 / 83.58 | element 2 |
| 4 | -473.608 | 0.2 | air |  |
| 5 | 72.408 | 4.98 | 1.4931 / 83.58 | element 3 |
| 6 | 151.422 | d6 | air |  |
| 7 | -70.409 | 1.5 | 1.4914 / 57.82 | element 4, diffractive |
| 8 | 41.271 | 1.95 | air | asphere |
| 9 | 65.998 | 3 | 1.762 / 40.36 | element 5, asphere |
| 10 | infinity | d10 | air | diffractive |
| 11 | infinity | 1.8 | air | stop |
| 12 | 65.465 | 1.7 | 1.84666 / 23.82 | element 6 |
| 13 | 35.046 | 3.06 | air |  |
| 14 | 72.96 | 3.6 | 1.5168 / 64.2 | element 7 |
| 15 | -119.366 | 0.5 | air |  |
| 16 | 41.049 | 4.8 | 1.5168 / 64.2 | element 8 |
| 17 | -59.112 | d17 | air |  |
| 18 | 271.752 | 1.7 | 1.7545 / 51.57 | element 9 |
| 19 | 39.459 | 1.95 | air |  |
| 20 | -176.891 | 3.59 | 1.67339 / 29.25 | element 10 |
| 21 | -23.787 | 0.01 | 1.514 / 42.83 | element 11 |
| 22 | -23.787 | 1.7 | 1.7545 / 51.57 | element 12 |
| 23 | 179.437 | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | 0 | -4.3441E-06 |
| 9 | 0 | -2.2445E-06 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | 4.369E-04 | 0 | 0 | 0 |
| 10 | -3.555E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | table |
| f_2 | focal length | position 2 | 291.7 | mm | 1.17 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the radius of surface 7 as 70.409. -70.409 is used, as in the third
  embodiment. Only so the printed focal lengths follow.
- Misprint: the patent prints 4.097 for the space 6 at the long end. 64.097 is used. Then the lens
  has the printed length of 113.000 in both positions.
- Misprint: the patent prints the term C1 of the diffractive surface 7 as 4.369 x 10^4. 10^-4 is
  used. It gives the printed power of the diffractive surface, -8.7 x 10^-4.
- Diffractive terms: their sign was tested with the printed power of the diffractive surface (table
  6 of the patent, twice C1 with the opposite sign) and with the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
