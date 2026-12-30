# Viewfinder eyepiece, 3 elements, 22.31 mm

- lens: US8345139B2/example-3
- source: US8345139B2
- example: Numerical Example 3, in text.md
- type: viewfinder eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 22.31
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens for viewfinder". It
has 3 elements and four aspheric surfaces. The focal length is 22.31 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 8.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 6.6.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d1 | d7 |
|---|---|---|---|
| 1 | 22.31 | 11.89 | 20.24 |
| 2 | 22.31 | 15.13 | 17 |
| 3 | 22.31 | 16.35 | 15.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | display |
| 2 | 12.812 | 12 | 1.49171 / 57.4 | element 1, asphere |
| 3 | -125.406 | 2.4 | air | asphere |
| 4 | 43.013 | 1.5 | 1.84666 / 23.8 | element 2 |
| 5 | 16.582 | 1.6 | air |  |
| 6 | 15.879 | 7.2 | 1.49171 / 57.4 | element 3, asphere |
| 7 | -35.745 | d7 | air | asphere |
| 8 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.79988 | 3.06656E-05 | -2.25923E-08 | 1.70587E-10 |
| 3 | 5.54314 | 1.43005E-05 | -1.2779E-08 | -4.39255E-11 |
| 6 | -0.154392 | -6.19599E-05 | 4.0553E-07 | -4.48876E-10 |
| 7 | 1.36022 | 1.11235E-06 | 1.21699E-07 | 2.65862E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.31 | mm | 0.02 | printed | table of Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 22.31 | mm | 0.02 | printed | table of Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 22.31 | mm | 0.02 | printed | table of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -5.99, -0.00 and 2.50 dioptres
  in the three positions. The patent prints -6, 0 and 2.5.
- The field is half the diagonal of the display, from the ratio 0.59 of diagonal and focal length in
  Table 1 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
