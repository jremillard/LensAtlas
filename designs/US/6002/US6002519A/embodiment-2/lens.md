# Telephoto zoom with image stabilizer and diffractive surface, 102.5 to 291.7 mm, embodiment 2

- lens: US6002519A/embodiment-2
- source: US6002519A
- example: Embodiment 2, in text.md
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
| 1 | 102.5 | 4.6 | 5 | 35.932 | 22.793 | 35.002 |
| 2 | 291.7 | 5.8 | 60.762 | 1.971 | 0.992 | 90.7643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.661 | 2 | 1.6815 / 36.64 | element 1 |
| 2 | 70.442 | 0.1 | air |  |
| 3 | 70.442 | 7.8 | 1.4931 / 83.58 | element 2 |
| 4 | -373.18 | 0.2 | air |  |
| 5 | 69.549 | 4.98 | 1.4931 / 83.58 | element 3 |
| 6 | 171.852 | d6 | air |  |
| 7 | -75.058 | 2.317 | 1.4927 / 57.49 | element 4 |
| 8 | 46.488 | 2.95 | air | diffractive, asphere |
| 9 | 73.653 | 3 | 1.762 / 40.36 | element 5, asphere |
| 10 | 470.522 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 64.435 | 1.7 | 1.84666 / 23.82 | element 6 |
| 13 | 34.084 | 3.06 | air |  |
| 14 | 89.529 | 3.6 | 1.5168 / 64.2 | element 7 |
| 15 | -115.076 | 0.5 | air |  |
| 16 | 40.487 | 4.8 | 1.5168 / 64.2 | element 8 |
| 17 | -51.703 | d17 | air |  |
| 18 | 260.23 | 1.7 | 1.7545 / 51.57 | element 9 |
| 19 | 35.308 | 1.95 | air |  |
| 20 | -98.744 | 3.59 | 1.67339 / 29.25 | element 10 |
| 21 | -21.925 | 0.01 | 1.514 / 42.83 | element 11 |
| 22 | -21.925 | 1.7 | 1.7545 / 51.57 | element 12 |
| 23 | -549.393 | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -3.8348E-06 | 4.4405E-08 | -9.5194E-09 | 1.9816E-11 | 3.7202E-13 | 1.1225E-16 |
| 9 | 0 | -1.7683E-06 | 6.9642E-08 | -9.4393E-09 | -3.2629E-11 | 1.2889E-13 | 9.3944E-16 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 8 | 1.546E-04 | 1.041E-06 | -1.718E-09 | -3.303E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | table |
| f_2 | focal length | position 2 | 291.7 | mm | 1.17 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index: the table of this embodiment prints indexes of another wavelength (1.50733 for the glass
  with the Abbe number 64.20, which has 1.51680 at the d line and 1.50731 at 1014 nm). The third
  embodiment uses the same nine glasses, known by their Abbe numbers, and prints their indexes at
  the d line. Those are used here. With them the focal lengths are as printed; with the printed
  indexes they are 103.19 and 288.89.
- Diffractive terms: their sign was tested with the printed power of the diffractive surface (table
  6 of the patent, twice C1 with the opposite sign) and with the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
