# Headset eyepiece, 3 elements, 15.59 mm

- lens: US12619081B2/numerical-example
- source: US12619081B2
- example: Numerical Example, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.59
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and display apparatus".
It has 3 elements and five aspheric surfaces. The focal length is 15.59 mm. The light is reflected
twice between a half mirror and a reflective polarizer, so the eyepiece is short. A diffractive
surface corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 6 mm diameter at the stop.
- Field: not given.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | sphere | infinity | 1.72 | 1.49171 / 57.4 | element 1 |
| 3 | even asphere | -82.44 | 0.5 | 1.445 / 39 | element 2 |
| 4 | even asphere | -82.44 | 0.5 | air |  |
| 5 | sphere | infinity | 8.72 | 1.5439 / 56 | element 3 |
| 6 | even asphere | -43.63 | -8.72 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.5 | air |  |
| 8 | even asphere | -82.44 | 0.5 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | 8.72 | 1.5439 / 56 | element 3, passed again |
| 10 | even asphere | -43.63 | 1.5 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.59785E-05 | -1.31622E-08 |
| 4 | 0 | 1.59785E-05 | -1.31622E-08 |
| 6 | -1.40265 | 8.30149E-07 | 0 |
| 8 | 0 | 1.59785E-05 | -1.31622E-08 |
| 10 | -1.40265 | 8.30149E-07 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -7.28E-04 | -5.96E-06 | 8.36E-09 | 4.36956E-11 | -7.44942E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.59 | mm | 0.06236 | printed | the data of Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- Surface 3 is a diffraction grating of rings between two plastics that are cemented. Its phase
  polynomial has the design wavelength and order 1; the coefficients are entered as printed.
- The text names the coefficients C2, C4 and so on for the powers 2, 4 and so on. Its formula
  counts them C1, C2, C3. The half field, the image height and the wavelength are not printed with
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
