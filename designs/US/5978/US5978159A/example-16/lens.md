# Simple camera lens with a diffractive surface, 36.1 mm, F/8, example 16

- lens: US5978159A/example-16
- source: US5978159A
- example: Example 16, in text.md
- type: camera lens
- elements: 2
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.03645 | 3.91802 | 1.60342 / 38.01 | element 1, asphere |
| 2 | 6.33133 | 1.60282 | air | asphere |
| 3 | -53.44303 | 0 | 1001 / -3.45 | diffractive element |
| 4 | -53.43722 | 2.84551 | 1.63854 / 55.38 | element 2 |
| 5 | -10.3964 | 1 | air | asphere |
| 6 | infinity | 32.9 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.6933E-04 | -5.5657E-06 | -3.6642E-09 | -1.8218E-09 |
| 2 | 0 | 6.5371E-05 | 3.4012E-06 | -4.5904E-07 | 6.2789E-08 |
| 5 | 0 | -2.8991E-04 | -1.6823E-05 | 9.4645E-07 | -6.225E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.1 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 32.9 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
