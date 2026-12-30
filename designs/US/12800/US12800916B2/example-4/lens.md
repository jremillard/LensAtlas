# Headset eyepiece, 2 elements, 25.31 mm

- lens: US12800916B2/example-4
- source: US12800916B2
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.31
- f_number: 12.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Kantatsu from the patent "Optical system". It has 2 elements and several
aspheric surfaces. The focal length is 25.31 mm, with a half field of 45 degrees. The light is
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
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 100 | 0.068 | 1.492 / 57.44 | film or plate |
| 3 | even asphere | 100 | 3.6501 | 1.544 / 55.93 | element 1 |
| 4 | sphere | infinity | 0.3 | air |  |
| 5 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 6 | sphere | infinity | 0 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.172 | 1.492 / 57.44 | film or plate |
| 8 | sphere | infinity | -0.3 | air |  |
| 9 | sphere | infinity | -3.6501 | 1.544 / 55.93 | element 1, passed again |
| 10 | even asphere | 100 | 0 | air |  |
| 11 | even asphere | 100 | -0.068 | 1.492 / 57.44 | film or plate |
| 12 | even asphere | 100 | 0 | mirror | half mirror or reflecting polarizer |
| 13 | even asphere | 100 | 0.068 | 1.492 / 57.44 | film or plate |
| 14 | even asphere | 100 | 3.6501 | 1.544 / 55.93 | element 1, passed again |
| 15 | sphere | infinity | 0.3 | air |  |
| 16 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 17 | sphere | infinity | 0.5 | 1.517 / 64.2 | film or plate |
| 18 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 19 | sphere | infinity | 0.3 | air |  |
| 20 | sphere | infinity | 3.6501 | 1.544 / 55.93 | element 2 |
| 21 | even asphere | -100 | 0.068 | 1.492 / 57.44 | film or plate |
| 22 | even asphere | -100 | 19.1815 | air |  |
| 23 | sphere | infinity | 0.226 | 1.458 / 67.82 | cover plate |
| 24 | sphere | infinity | 0 | air | to the image |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 3 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 10 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 11 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 12 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 13 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 14 | 4.301123 | 1.730072E-05 | -1.419245E-07 | 5.456371E-10 | -1.0321E-12 | 8E-16 |
| 21 | 4.301123 | -1.730072E-05 | 1.419245E-07 | -5.456371E-10 | 1.0321E-12 | -8E-16 |
| 22 | 4.301123 | -1.730072E-05 | 1.419245E-07 | -5.456371E-10 | 1.0321E-12 | -8E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.31 | mm | 0.101 | printed | lens table of example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light starts at the pupil of the eye (surface 1), passes the first lens three times and is
  reflected at surface 6 and at surface 12. Between the two reflections the distances are negative.
- Printed image height 14.4 mm.
- **Misprint:** the table prints an infinite radius for surface 22, the outer face of the film on
  the second lens. -100 mm is used, like surface 21 and like the same film in example 5. Only then
  the printed focal length and image height follow (27.96 mm as printed).
- Off the axis the rays of this example meet only within 0.2 to 0.4 mm, in the other examples within
  0.1 mm. No single misprint explains it.
- Printed focal lengths of the single lenses: 183.723 and 183.723 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
