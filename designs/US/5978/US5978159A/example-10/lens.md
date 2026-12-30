# Simple camera lens with a diffractive surface, 36.14 mm, F/8, example 10

- lens: US5978159A/example-10
- source: US5978159A
- example: Example 10, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.14
- f_number: 8.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of few elements for simple cameras, by Olympus. One surface carries a fine diffractive
pattern, whose color error has the opposite sign of that of glass. So the colors are corrected
without a second kind of glass, and the stop stands close to the pattern.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | air | stop |
| 2 | 7.87896 | 2.38715 | 1.63854 / 55.38 | element 1, asphere |
| 3 | 20.16269 | 0.93137 | air |  |
| 4 | -5.56618 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 5 | -5.56608 | 0.1 | 1.52288 / 52.5 | element 2 |
| 6 | -5.56608 | 2.60967 | 1.7495 / 35.27 | element 3 |
| 7 | -8.18851 | 33.18 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.8651E-04 | 2.3985E-05 | 2.0588E-06 | 6.2312E-10 |
| 4 | 0 | -7.518E-08 | 6.3634E-10 | 6.5392E-10 | -2.2491E-10 |
| 7 | 0 | 3.4101E-04 | 2.2906E-05 | -2.7705E-07 | 3.6877E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.14 | mm | 0.145 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 33.18 | mm | 0.145 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
