# Camera lens, 4 elements, 1 mm, f/2

- lens: US5400072A/table-1
- source: US5400072A
- example: Tables 1 and 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a tiny video camera by Hitachi, from the patent "Video camera unit having an
airtight mounting arrangement for an image sensor chip". It has four plastic lenses, three of them
with one aspheric face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.888 | 0.208 | 1.492 / 56 | element 1 |
| 2 | 0.848 | 0.436 | air |  |
| 3 | -1.024 | 0.366 | 1.492 / 56 | element 2 |
| 4 | 13.381 | 0.21 | air |  |
| 5 | 1.039 | 0.488 | 1.492 / 56 | element 3, asphere |
| 6 | -0.725 | 0.229 | air | asphere |
| 7 | 0.996 | 0.416 | 1.492 / 56 | element 4, asphere |
| 8 | 1.06 | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.6274E+00 | 1.5389E+01 | -1.4107E+02 | 4.3075E+02 |
| 6 | 0 | 3.8409E-01 | -7.6971E+00 | 4.0105E+01 | -2.8808E+01 |
| 7 | 0 | -3.0227E-01 | 3.6332E+00 | -2.5175E+01 | 5.41E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Tables 1 and 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.55 | mm | 0.006 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text does not say where the stop is. Surface 5 is used for drawings.
- Minus signs are lost in the text of table 2 too, as in table 1. The column SA says that A4 is
  negative on surfaces 5 and 7 and positive on surface 6. The signs of A6, A8 and A10 are as printed
  on surfaces 5 and 7 and all reversed on surface 6, like its radius. With these signs the light
  over the field comes to a point of about 10 micrometres, with the others it does not.
- The aspheric terms of table 2 are not scaled to the focal length of 1 like the radii. They belong
  to the real lens of 4.81 mm focal length and are converted here: A4 times 4.81^3, A6 times 4.81^5
  and so on. The column SA of the Seidel table proves this: the factors from surfaces 5, 6 and 7 are
  111.1, 111.1 and 110.5; only d4 = 0.210 makes them equal.
- The table has three misprints: r5 is 1.039 (printed 2.039) and r6 is negative (printed without a
  sign), both from the Petzval column of table 3; d4 is 0.210 (printed 0.332). With 0.210 the focal
  length is 1.000 (else 0.935) and the image distance 0.555, printed 0.55.
- The table is scaled to a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
