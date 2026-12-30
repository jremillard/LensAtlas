# Simple camera lens with a diffractive surface, 36.23 mm, F/8, example 5

- lens: US5978159A/example-5
- source: US5978159A
- example: Example 5, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.23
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
| 1 | infinity | 3.4034 | air | stop |
| 2 | 6.58384 | 1.2 | 1.57099 / 50.8 | element 1, asphere |
| 3 | 6.87553 | 0 | 1001 / -3.45 | diffractive element |
| 4 | 6.87561 | 2.30073 | air | asphere |
| 5 | -13.48876 | 1.2 | 1.63854 / 55.38 | element 2 |
| 6 | -9.9466 | 33.79 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6318 | -1.1042E-04 | 4.02E-05 | -2.8152E-06 | 1.2034E-07 |
| 4 | -0.0765 | 2.9184E-05 | 6.4199E-07 | 6.4026E-09 | 5.2385E-10 |
| 6 | -0.2013 | 5.1608E-05 | -1.1148E-06 | 6.8045E-08 | -8.1066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.23 | mm | 0.145 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 33.79 | mm | 0.145 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
