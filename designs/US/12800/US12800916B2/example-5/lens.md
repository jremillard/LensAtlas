# Headset eyepiece, 2 elements, 20.67 mm

- lens: US12800916B2/example-5
- source: US12800916B2
- example: Example 5, in text.md
- type: headset eyepiece
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.67
- f_number: 10
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Kantatsu from the patent "Optical system". It has 2 elements and several
aspheric surfaces. The focal length is 20.67 mm, with a half field of 45 degrees. The light is
reflected twice between a half mirror and a reflecting polarizer, so the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 81 | 0.068 | 1.492 / 57.44 | film or plate |
| 3 | even asphere | 81 | 3.8758 | 1.544 / 55.93 | element 1 |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | infinity | 0.072 | 1.492 / 57.44 | film or plate |
| 6 | sphere | infinity | 0 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.072 | 1.492 / 57.44 | film or plate |
| 8 | sphere | infinity | -3.8758 | 1.544 / 55.93 | element 1, passed again |
| 9 | even asphere | 81 | 0 | air |  |
| 10 | even asphere | 81 | -0.068 | 1.492 / 57.44 | film or plate |
| 11 | even asphere | 81 | 0 | mirror | half mirror or reflecting polarizer |
| 12 | even asphere | 81 | 0.068 | 1.492 / 57.44 | film or plate |
| 13 | even asphere | 81 | 3.8758 | 1.544 / 55.93 | element 1, passed again |
| 14 | sphere | infinity | 0 | air |  |
| 15 | sphere | infinity | 0.072 | 1.492 / 57.44 | film or plate |
| 16 | sphere | infinity | 0.5 | 1.517 / 64.2 | film or plate |
| 17 | sphere | infinity | 0.072 | 1.492 / 57.44 | film or plate |
| 18 | sphere | infinity | 3.8758 | 1.544 / 55.93 | element 2 |
| 19 | even asphere | -81 | 0.068 | 1.492 / 57.44 | film or plate |
| 20 | even asphere | -81 | 14.9659 | air |  |
| 21 | sphere | infinity | 0.226 | 1.458 / 67.82 | cover plate |
| 22 | sphere | infinity | 0 | air | to the image |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 3 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 9 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 10 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 11 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 12 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 13 | -46.09813 | 1.083874E-05 | -4.368245E-08 | 1.620081E-10 | -3.802E-13 | 4E-16 |
| 19 | -46.09813 | -1.083874E-05 | 4.368245E-08 | -1.620081E-10 | 3.802E-13 | -4E-16 |
| 20 | -46.09813 | -1.083874E-05 | 4.368245E-08 | -1.620081E-10 | 3.802E-13 | -4E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.67 | mm | 0.0827 | printed | lens table of example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light starts at the pupil of the eye (surface 1), passes the first lens three times and is
  reflected at surface 6 and at surface 11. Between the two reflections the distances are negative.
- Printed image height 14.5 mm.
- Printed focal lengths of the single lenses: 148.815 and 148.815 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
