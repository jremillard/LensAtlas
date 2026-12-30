# Headset eyepiece, 2 elements, 15.52 mm

- lens: US12517327B2/example-3
- source: US12517327B2
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.52
- f_number: 1.94
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Kantatsu from the patent "Optical system". It has 2 elements and two aspheric
surfaces. The focal length is 15.52 mm, with a half field of 45 degrees. The light is reflected
twice between a half mirror and a reflecting polarizer, so the eyepiece is short.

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
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | sphere | 100 | 0 | 1.492 / 57.44 |  |
| 3 | sphere | 100 | 0.088 | 1.492 / 57.44 | film or plate |
| 4 | sphere | 100 | 0 | air |  |
| 5 | sphere | 100 | 5.7121 | 1.535 / 55.69 | element 1 |
| 6 | even asphere | -52.6351 | 1.2009 | air |  |
| 7 | sphere | infinity | 0.062 | 1.492 / 57.44 | film or plate |
| 8 | sphere | infinity | 0 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | -0.062 | 1.492 / 57.44 | film or plate |
| 10 | sphere | infinity | -1.2009 | air |  |
| 11 | even asphere | -52.6351 | -5.7121 | 1.535 / 55.69 | element 1, passed again |
| 12 | sphere | 100 | 0 | air |  |
| 13 | sphere | 100 | -0.088 | 1.492 / 57.44 | film or plate |
| 14 | sphere | 100 | 0 | mirror | half mirror or reflecting polarizer |
| 15 | sphere | 100 | 0.088 | 1.492 / 57.44 | film or plate |
| 16 | sphere | 100 | 0 | air |  |
| 17 | sphere | 100 | 5.7121 | 1.535 / 55.69 | element 1, passed again |
| 18 | even asphere | -52.6351 | 1.2009 | air |  |
| 19 | sphere | infinity | 0.062 | 1.492 / 57.44 | film or plate |
| 20 | sphere | infinity | 0.7 | 1.517 / 64.2 | film or plate |
| 21 | sphere | infinity | 0.062 | 1.492 / 57.44 | film or plate |
| 22 | sphere | infinity | 0.5009 | air |  |
| 23 | even asphere | 52.6351 | 5.7121 | 1.535 / 55.69 | element 2 |
| 24 | sphere | -100 | 0 | air |  |
| 25 | sphere | -100 | 0.088 | 1.492 / 57.44 | film or plate |
| 26 | sphere | -100 | 0 | 1.492 / 57.44 |  |
| 27 | sphere | -100 | 4.2481 | air |  |
| 28 | sphere | infinity | 0.226 | 1.458 / 67.82 | cover plate |
| 29 | sphere | infinity | 0 | air | to the image |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 6.838552E-06 | 3.247035E-08 | -1.410363E-10 | 1.00205E-13 | 2.84048E-16 | -5.579512E-20 |
| 11 | 0 | 6.838552E-06 | 3.247035E-08 | -1.410363E-10 | 1.00205E-13 | 2.84048E-16 | -5.579512E-20 |
| 18 | 0 | 6.838552E-06 | 3.247035E-08 | -1.410363E-10 | 1.00205E-13 | 2.84048E-16 | -5.579512E-20 |
| 23 | 0 | -6.838552E-06 | -3.247035E-08 | 1.410363E-10 | -1.00205E-13 | -2.84048E-16 | 5.579512E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.52 | mm | 0.0621 | printed | lens table of example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light starts at the pupil of the eye (surface 1), passes the first lens three times and is
  reflected at surface 8 and at surface 14. Between the two reflections the distances are negative.
- Printed image height 12.94 mm.
- Printed focal lengths of the single lenses: 65.331 and 65.331 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
