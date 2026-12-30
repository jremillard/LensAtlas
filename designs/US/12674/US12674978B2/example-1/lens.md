# Headset eyepiece, 3 elements, 15.681 mm

- lens: US12674978B2/example-1
- source: US12674978B2
- example: Numerical Example 1, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.681
- f_number: not given
- half_field_deg: 46.245
- wavelength_um: 0.53
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and display apparatus".
It has 3 elements and seven aspheric surfaces. The focal length is 15.681 mm, with a half field of
46.245 degrees. The light is reflected twice between a half mirror and a reflective polarizer, so
the eyepiece is short. A diffractive surface corrects the color.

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
- Half field: 46.245 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13.407 | air | pupil of the eye, stop |
| 2 | even asphere | -57.7009 | 0.1 | 1.645 / 38 | element 1 |
| 3 | even asphere | -57.7009 | 3.086 | 1.588 / 28.8 | element 2 |
| 4 | even asphere | -28.923 | 1.517 | air |  |
| 5 | even asphere | -27.709 | 8.058 | 1.5439 / 56 | element 3 |
| 6 | even asphere | -26.7625 | -8.058 | mirror | half mirror or reflecting polarizer |
| 7 | even asphere | -27.709 | 8.058 | mirror | half mirror or reflecting polarizer |
| 8 | even asphere | -26.7625 | 1.501 | air |  |
| 9 | sphere | infinity | 0.281 | 1.4917 / 57.4 | plane plate |
| 10 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 11 | sphere | infinity | 0 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.82499E-05 | -9.79039E-08 | 0 | 0 |
| 3 | 0 | 1.82499E-05 | -9.79039E-08 | 0 | 0 |
| 4 | -11.1177 | 6.08389E-06 | -3.4612E-08 | 0 | 0 |
| 5 | 0 | 2.53772E-05 | -7.77715E-08 | 1.53979E-10 | 0 |
| 6 | -4.4308 | -2.80832E-05 | 4.93994E-08 | -1.11631E-10 | 9.84584E-14 |
| 7 | 0 | 2.53772E-05 | -7.77715E-08 | 1.53979E-10 | 0 |
| 8 | -4.4308 | -2.80832E-05 | 4.93994E-08 | -1.11631E-10 | 9.84584E-14 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -1.65617E-04 | -2.69629E-06 | -1.19358E-09 | 4.92304E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.681 | mm | 0.062724 | printed | the data of Numerical Example 1 in text.md |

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
- The image height is printed as 11.584 mm. A ray through the middle of the pupil at 46.245 degrees
  lands at 11.62 mm.
- Surface 3 is a diffraction grating of rings between two plastics that are cemented. Its phase
  polynomial has the design wavelength and order 1; the coefficients are entered as printed, where
  C1, C2, C3 and so on belong to the powers 2, 4, 6 of the height.
- The table was read by an AI from the text of the patent and traced before it was taken.
