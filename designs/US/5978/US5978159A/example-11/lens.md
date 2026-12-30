# Simple camera lens with a diffractive surface, 35.91 mm, F/8, example 11

- lens: US5978159A/example-11
- source: US5978159A
- example: Example 11, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.91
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
| 1 | 7.05746 | 2.3 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 14.08423 | 0 | 1001 / -3.45 | diffractive element |
| 3 | 14.08473 | 2.29582 | air |  |
| 4 | infinity | 4.48559 | air | stop |
| 5 | -10.25229 | 4.50403 | 1.58423 / 30.49 | element 2, asphere |
| 6 | -15.83454 | 21.52 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.3262E-05 | 8.1332E-07 | -6.2628E-08 | 1.5511E-09 |
| 5 | 0.2201 | -5.2563E-04 | -7.8289E-05 | 5.5639E-06 | -2.4568E-07 |
| 6 | 0 | -1.3974E-04 | -8.0349E-06 | 1.9598E-07 | -2.8489E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.91 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 21.52 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
