# Telephoto zoom with image stabilizer and diffractive surface, 102.5 to 291.7 mm, embodiment 1

- lens: US6002519A/embodiment-1
- source: US6002519A
- example: Embodiment 1, in text.md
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
- The aspheres of this patent also have a term with the fifth power of r (A5).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | 2.477 | 33.163 | 23.481 | 35.0022 |
| 2 | 291.7 | 5.8 | 56.158 | 1.971 | 0.992 | 80.5801 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.011 | 2 | 1.6815 / 36.64 | element 1 |
| 2 | 65.689 | 0.1 | air |  |
| 3 | 65.689 | 7.8 | 1.4931 / 83.58 | element 2 |
| 4 | -382.137 | 0.2 | air |  |
| 5 | 61.149 | 4.98 | 1.4931 / 83.58 | element 3 |
| 6 | 220.307 | d6 | air |  |
| 7 | -104.899 | 1.7 | 1.713 / 53.93 | element 4 |
| 8 | 52.535 | 2.95 | air | diffractive, asphere |
| 9 | 84.723 | 3 | 1.7495 / 35.17 | element 5, asphere |
| 10 | -560.742 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 61.706 | 1.7 | 1.84666 / 23.82 | element 6 |
| 13 | 33.598 | 3.06 | air |  |
| 14 | 79.103 | 3.6 | 1.48749 / 70.44 | element 7 |
| 15 | -84.496 | 0.5 | air |  |
| 16 | 43.019 | 4.8 | 1.48749 / 70.44 | element 8 |
| 17 | -44.692 | d17 | air |  |
| 18 | -331.84 | 1.7 | 1.7545 / 51.57 | element 9 |
| 19 | 32.788 | 1.95 | air |  |
| 20 | -42.985 | 3.59 | 1.70055 / 27.58 | element 10 |
| 21 | -17.916 | 0.01 | 1.514 / 42.83 | element 11 |
| 22 | -17.916 | 1.7 | 1.7545 / 51.57 | element 12 |
| 23 | -61.643 | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -3.3247E-06 | 1.3062E-07 | -9.1926E-09 | 4.2267E-12 | 1.0985E-13 | -5.2246E-16 |
| 9 | 0 | -2.9424E-06 | 4.8339E-08 | -4.6492E-09 | 2.0934E-12 | -1.0223E-13 | -4.1626E-17 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 8 | 1.838E-04 | 6.832E-07 | -3.499E-11 | -9.127E-12 |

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
