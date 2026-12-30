# Simple camera lens with a diffractive surface, 48.58 mm, F/8, example 1

- lens: US5978159A/example-1
- source: US5978159A
- example: Example 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.58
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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.91373 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 2 | 6.91384 | 2.29102 | 1.6968 / 55.53 | element 1 |
| 3 | 6.21043 | 1.57116 | air |  |
| 4 | infinity | 2.74 | air | stop |
| 5 | 38.3024 | 2.5 | 1.51633 / 64.14 | element 2 |
| 6 | -145.27686 | 39.04 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0175 | 6.5806E-06 | 1.3958E-07 | 1.9281E-09 | 1.0779E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.58 | mm | 0.194 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 39.04 | mm | 0.194 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
