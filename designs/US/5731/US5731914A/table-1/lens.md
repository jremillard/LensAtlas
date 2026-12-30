# Zoom lens with a diffractive surface, 4 elements, 35 to 70 mm

- lens: US5731914A/table-1
- source: US5731914A
- example: Table 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 35 to 69.725
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for 35 mm film with four elements only. The rings on the back of the first lens
take away color fringes that would otherwise need more lenses. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ and so on, in mm, at the design
  wavelength of 546.1 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 35 | not given | not given | 2 | 17.12251 | 4.112268 |
| 2 | 43.958 | not given | not given | 6.2546 | 11.44714 | 11.74257 |
| 3 | 52.549 | not given | not given | 8.8171 | 7.35231 | 19.38294 |
| 4 | 61.12 | not given | not given | 10.475 | 4.2253 | 27.1643 |
| 5 | 69.725 | not given | not given | 11.7043 | 1.76218 | 35.00255 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.014021 | 10.990291 | 1.510452 / 61.42 | element 1, asphere |
| 2 | 22.581027 | 2.00003 | air | diffractive |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | d4 | air |  |
| 5 | -10.494886 | 1.999689 | 1.59452 / 31.16 | element 2 |
| 6 | -12.628896 | 0.25 | air | asphere |
| 7 | 59.691599 | 4.810409 | 1.510452 / 61.42 | element 3 |
| 8 | -20.350164 | 0 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | -20.239879 | 2.004251 | 1.489147 / 70.45 | element 4 |
| 11 | 144.080628 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5668E-06 | -1.9163E-07 | 6.9399E-09 | -1.3651E-10 | 1.2381E-12 | -4.2711E-15 |
| 6 | 0 | 2.7538E-05 | -2.8872E-07 | 1.5159E-08 | -2.4898E-10 | 1.1492E-12 | 8.0442E-15 |
| 11 | 0 | -1.6954E-05 | 3.4995E-08 | 2.5422E-10 | -2.6943E-12 | 9.0212E-15 | -1.0003E-17 |

Diffractive surface:

| surface | C2 |
|---|---|
| 2 | -7.550000e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints only the shortest focal length, 35 mm. The others are calculated.
- The table prints 0, 7.53281, 15.2514, 23.1477, 31.1377 for the space behind surface 11. The
  paraxial image is 3.9 to 4.2 mm farther away at every position. The text says that this surface is
  about 4 mm from the film at the shortest focal length, so the printed spaces count from there.
- The table was read by an AI from the text of the patent and traced before it was taken.
