# Simple camera lens with a diffractive surface, 36.07 mm, F/8, example 6

- lens: US5978159A/example-6
- source: US5978159A
- example: Example 6, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.07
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
| 1 | infinity | 3.05845 | air | stop |
| 2 | 9.97541 | 2.47667 | 1.49241 / 57.66 | element 1, asphere |
| 3 | 12.19426 | 1.45021 | air |  |
| 4 | -11.88229 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 5 | -11.88196 | 2.24201 | 1.49241 / 57.66 | element 2 |
| 6 | -9.08945 | 33.72 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3961E-04 | 4.0138E-06 | 0 | 0 |
| 4 | -0.0186 | -1.3469E-06 | -1.6823E-08 | 4.8156E-10 | -1.3513E-11 |
| 6 | -0.1908 | 7.7812E-05 | -3.3883E-06 | 2.0185E-07 | 2.3491E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.07 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 33.72 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
