# Headset eyepiece, 4 elements, 13.208 mm

- lens: US12674978B2/example-2
- source: US12674978B2
- example: Numerical Example 2, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.208
- f_number: not given
- half_field_deg: 45.23
- wavelength_um: 0.53
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and display apparatus".
It has 4 elements and ten aspheric surfaces. The focal length is 13.208 mm, with a half field of
45.23 degrees. The light is reflected twice between a half mirror and a reflective polarizer, so the
eyepiece is short. A diffractive surface corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at a distance of -1612 from surface 1.
- Stop: surface 1.
- Aperture: 6 mm diameter at the stop.
- Half field: 45.23 degrees.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11.846 | air | pupil of the eye, stop |
| 2 | even asphere | 249.8967 | 0.1 | 1.67 / 40 | element 1 |
| 3 | even asphere | 249.8967 | 2.943 | 1.61 / 30 | element 2 |
| 4 | even asphere | -58.5295 | 1.385 | air |  |
| 5 | even asphere | -26.8828 | 1.987 | 1.6355 / 23.9 | element 3 |
| 6 | even asphere | -20.7501 | 4.662 | 1.5439 / 56 | element 4 |
| 7 | even asphere | -23.8851 | -4.662 | mirror | half mirror or reflecting polarizer |
| 8 | even asphere | -20.7479 | -1.987 | 1.6355 / 23.9 | element 3, passed again |
| 9 | even asphere | -26.8828 | 1.987 | mirror | half mirror or reflecting polarizer |
| 10 | even asphere | -20.7501 | 4.662 | 1.5439 / 56 | element 4, passed again |
| 11 | even asphere | -23.8851 | 1.5 | air |  |
| 12 | sphere | infinity | 0.281 | 1.4917 / 57.4 | plane plate |
| 13 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 14 | sphere | infinity | 0 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.58936E-05 | 1.74583E-07 | 0 | 0 |
| 3 | 0 | -3.58936E-05 | 1.74583E-07 | 0 | 0 |
| 4 | 2.03706 | 2.88105E-05 | -3.18881E-07 | 1.52497E-09 | 0 |
| 5 | 0 | 6.71268E-05 | -7.96586E-08 | 1.17429E-10 | 5.76658E-14 |
| 6 | -2.23063 | 5.55829E-05 | 0 | 0 | 0 |
| 7 | -7.99529 | -6.31775E-05 | 3.31864E-07 | -1.00793E-09 | 1.75581E-12 |
| 8 | -2.23063 | 5.55829E-05 | 0 | 0 | 0 |
| 9 | 0 | 6.71268E-05 | -7.96586E-08 | 1.17429E-10 | 5.76658E-14 |
| 10 | -2.23063 | 5.55829E-05 | 0 | 0 | 0 |
| 11 | -7.99529 | -6.31775E-05 | 3.31864E-07 | -1.00793E-09 | 1.75581E-12 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -3.81126E-04 | -1.02216E-05 | 2.96486E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.208 | mm | 0.052832 | printed | the data of Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The picture stands 1612 mm in front of the eye. The table runs away from the eye, so the light
  starts as if it went toward a point 1612 mm behind the pupil; the object distance is negative.
- The text says that the design wavelength of the grating is 530 nm. The indices are for the d line,
  which makes the focal length about 0.3 % longer than printed.
- The image height is printed as 8.761 mm. A ray through the middle of the pupil at 45.23 degrees
  lands at 8.79 mm.
- Surface 3 is a diffraction grating of rings between two plastics that are cemented. Its phase
  polynomial has the design wavelength and order 1; the coefficients are entered as printed, where
  C1, C2, C3 and so on belong to the powers 2, 4, 6 of the height.
- The table was read by an AI from the text of the patent and traced before it was taken.
