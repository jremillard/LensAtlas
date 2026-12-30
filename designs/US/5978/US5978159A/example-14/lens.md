# Simple camera lens with a diffractive surface, 28.4 mm, F/8, example 14

- lens: US5978159A/example-14
- source: US5978159A
- example: Example 14, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.4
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
| 1 | 10.25543 | 7.83781 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 5.6283 | 8.99453 | air |  |
| 3 | infinity | 0.74914 | air | stop |
| 4 | 94.91775 | 0 | 1001 / -3.45 | diffractive element |
| 5 | 94.95548 | 16.43054 | 1.52542 / 55.78 | element 2 |
| 6 | -11.73144 | 27.99 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3631E-05 | 1.4664E-08 | -1.5347E-09 | 1.3247E-11 |
| 6 | 0 | 9.1625E-05 | -1.5954E-07 | 5.2916E-09 | 4.1098E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.4 | mm | 0.114 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 27.99 | mm | 0.114 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
