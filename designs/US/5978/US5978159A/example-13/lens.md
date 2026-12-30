# Simple camera lens with a diffractive surface, 36.1 mm, F/8, example 13

- lens: US5978159A/example-13
- source: US5978159A
- example: Example 13, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.1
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
| 1 | infinity | 1 | air | stop |
| 2 | 6.35269 | 1.3937 | 1.6727 / 32.1 | element 1, asphere |
| 3 | 4.916 | 1.8 | air | asphere |
| 4 | -30.98742 | 0 | 1001 / -3.45 | diffractive element |
| 5 | -30.98563 | 0.1 | 1.52288 / 52.5 | element 2 |
| 6 | -30.98563 | 1.83346 | 1.60311 / 60.64 | element 3 |
| 7 | -9.42965 | 35.68 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.9798E-04 | -4.1523E-05 | 4.5065E-06 | -5.8311E-07 |
| 3 | 0 | -1.1345E-03 | -8.8333E-06 | -4.1509E-06 | -8.4669E-08 |
| 7 | 0 | -2.8189E-04 | -2.7086E-05 | 1.4981E-06 | -9.505E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.1 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 35.68 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
