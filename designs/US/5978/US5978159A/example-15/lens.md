# Simple camera lens with a diffractive surface, 28.49 mm, F/8, example 15

- lens: US5978159A/example-15
- source: US5978159A
- example: Example 15, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.49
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
| 1 | 7.63416 | 3.33983 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 5.17443 | 0 | 1001 / -3.45 | diffractive element |
| 3 | 5.17454 | 1.13367 | air | asphere |
| 4 | -52.74007 | 2.2 | 1.6779 / 55.34 | element 2 |
| 5 | -9.91155 | 1 | air | asphere |
| 6 | infinity | 24.33 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.276E-04 | -4.8325E-06 | -5.6482E-07 | -3.3557E-09 |
| 3 | 0 | -1.3215E-07 | 7.6302E-08 | -1.1646E-08 | 6.3223E-10 |
| 5 | 0 | -5.1452E-04 | -1.0559E-05 | -1.519E-06 | -6.5933E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.49 | mm | 0.114 | printed | table |
| bf | paraxial focus from the last surface of the table |  | 24.33 | mm | 0.114 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
