# Telephoto zoom with image stabilizer and diffractive surface, 102.5 to 291.7 mm, embodiment 3

- lens: US6002519A/embodiment-3
- source: US6002519A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 102.5 to 291.7
- f_number: 4.6 to 5.83
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto zoom for single-lens reflex cameras, by Minolta. One lens moves sideways to steady the
picture when the hand shakes. One surface of this lens carries a fine diffractive pattern, so that
the shift gives no color fringes.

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
| 1 | 102.5 | 4.6 | 3.246 | 39.827 | 21.68 | 34.9994 |
| 2 | 291.7 | 5.83 | 61.789 | 1.971 | 0.992 | 93.5471 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.796 | 2 | 1.6815 / 36.64 | element 1 |
| 2 | 71.927 | 0.1 | air |  |
| 3 | 71.927 | 7.8 | 1.4931 / 83.58 | element 2 |
| 4 | -539.322 | 0.2 | air |  |
| 5 | 72.754 | 4.98 | 1.4931 / 83.58 | element 3 |
| 6 | 189.311 | d6 | air |  |
| 7 | -70.409 | 2.317 | 1.4927 / 57.49 | element 4, diffractive |
| 8 | 42.405 | 2.95 | air | asphere |
| 9 | 66.765 | 3 | 1.762 / 40.36 | element 5, asphere |
| 10 | 8095.2 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 66.748 | 1.7 | 1.84666 / 23.82 | element 6 |
| 13 | 34.145 | 3.06 | air |  |
| 14 | 78.505 | 3.6 | 1.5168 / 64.2 | element 7 |
| 15 | -139.566 | 0.5 | air |  |
| 16 | 39.884 | 4.8 | 1.5168 / 64.2 | element 8 |
| 17 | -53.724 | d17 | air |  |
| 18 | 280.878 | 1.7 | 1.7545 / 51.57 | element 9 |
| 19 | 40.578 | 1.95 | air |  |
| 20 | -155.183 | 3.59 | 1.67339 / 29.25 | element 10 |
| 21 | -22.459 | 0.01 | 1.514 / 42.83 | element 11 |
| 22 | -22.459 | 1.7 | 1.7545 / 51.57 | element 12 |
| 23 | 202.463 | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -4E-06 | -1.0124E-08 | -4.4091E-13 | 2.7238E-13 | 1.5046E-15 |
| 9 | 0 | -1.1862E-06 | -7.1444E-09 | -1.9632E-11 | -6.1942E-14 | 1.5776E-15 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | 8.056E-05 | 9.501E-07 | -1.47E-09 | -2.491E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | table |
| f_2 | focal length | position 2 | 291.7 | mm | 1.17 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive terms: their sign was tested with the printed power of the diffractive surface (table
  6 of the patent, twice C1 with the opposite sign) and with the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
