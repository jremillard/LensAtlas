# Simple camera lens with a diffractive surface, 35.94 mm, F/8, example 3

- lens: US5978159A/example-3
- source: US5978159A
- example: Example 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.94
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.62695 | 2 | 1.51633 / 64.15 | element 1 |
| 2 | 3203.77273 | 2 | air |  |
| 3 | infinity | 2.35882 | air | stop |
| 4 | -7.63487 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 5 | -7.63464 | 3 | 1.49241 / 57.66 | element 2 |
| 6 | -7.20525 | 35.73 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0002 | -1.1363E-07 | -3.4337E-08 | 4.3313E-09 | -2.0047E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.94 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 35.73 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
