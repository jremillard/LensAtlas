# Simple camera lens with a diffractive surface, 36.09 mm, F/8, example 8

- lens: US5978159A/example-8
- source: US5978159A
- example: Example 8, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.09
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.51696 | 2.5 | 1.744 / 44.78 | element 1, asphere |
| 2 | 10.52707 | 1.04033 | air |  |
| 3 | -15.46041 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 4 | -15.45937 | 0.1 | 1.52288 / 52.5 | element 2 |
| 5 | -15.45937 | 3 | 1.8044 / 39.59 | element 3 |
| 6 | -13.67783 | 1 | air |  |
| 7 | infinity | 32.06 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.188 | -7.5555E-05 | 4.2084E-06 | -2.6452E-07 | 4.4126E-09 |
| 3 | 0.4814 | 1.6249E-05 | 7.4952E-08 | 1.4691E-09 | -3.6227E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.09 | mm | 0.144 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 32.06 | mm | 0.144 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
