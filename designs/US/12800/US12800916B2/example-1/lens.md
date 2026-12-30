# Headset eyepiece, 2 elements, 23.2 mm

- lens: US12800916B2/example-1
- source: US12800916B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.2
- f_number: 11.6
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Kantatsu from the patent "Optical system". It has 2 elements and two aspheric
surfaces. The focal length is 23.2 mm, with a half field of 45 degrees. The light is reflected twice
between a half mirror and a reflecting polarizer, so the eyepiece is short.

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
| 3 | sphere | 100 | 0.068 | 1.492 / 57.44 | film or plate |
| 4 | sphere | 100 | 0 | air |  |
| 5 | sphere | 100 | 3.2957 | 1.544 / 55.93 | element 1 |
| 6 | even asphere | -401.2513 | 1.5866 | air |  |
| 7 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 8 | sphere | infinity | 0 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | -0.172 | 1.492 / 57.44 | film or plate |
| 10 | sphere | infinity | -1.5866 | air |  |
| 11 | even asphere | -401.2513 | -3.2957 | 1.544 / 55.93 | element 1, passed again |
| 12 | sphere | 100 | 0 | air |  |
| 13 | sphere | 100 | -0.068 | 1.492 / 57.44 | film or plate |
| 14 | sphere | 100 | 0 | mirror | half mirror or reflecting polarizer |
| 15 | sphere | 100 | 0.068 | 1.492 / 57.44 | film or plate |
| 16 | sphere | 100 | 0 | air |  |
| 17 | sphere | 100 | 3.2957 | 1.544 / 55.93 | element 1, passed again |
| 18 | even asphere | -401.2513 | 1.5866 | air |  |
| 19 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 20 | sphere | infinity | 0.5 | 1.517 / 64.2 | film or plate |
| 21 | sphere | infinity | 0.172 | 1.492 / 57.44 | film or plate |
| 22 | sphere | infinity | 1.0866 | air |  |
| 23 | even asphere | 401.2513 | 3.2957 | 1.544 / 55.93 | element 2 |
| 24 | sphere | -100 | 0 | air |  |
| 25 | sphere | -100 | 0.068 | 1.492 / 57.44 | film or plate |
| 26 | sphere | -100 | 0 | 1.492 / 57.44 |  |
| 27 | sphere | -100 | 15.2024 | air |  |
| 28 | sphere | infinity | 0.226 | 1.458 / 67.82 | cover plate |
| 29 | sphere | infinity | 0 | air | to the image |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 20 | -1.02257E-06 | 2.694257E-07 | -6.400911E-09 | 7.337807E-11 | -4.735854E-13 | 1.809151E-15 | -4.058114E-18 | 4.940757E-21 | -2.5205E-24 |
| 11 | 20 | -1.02257E-06 | 2.694257E-07 | -6.400911E-09 | 7.337807E-11 | -4.735854E-13 | 1.809151E-15 | -4.058114E-18 | 4.940757E-21 | -2.5205E-24 |
| 18 | 20 | -1.02257E-06 | 2.694257E-07 | -6.400911E-09 | 7.337807E-11 | -4.735854E-13 | 1.809151E-15 | -4.058114E-18 | 4.940757E-21 | -2.5205E-24 |
| 23 | 20 | 1.02257E-06 | -2.694257E-07 | 6.400911E-09 | -7.337807E-11 | 4.735854E-13 | -1.809151E-15 | 4.058114E-18 | -4.940757E-21 | 2.5205E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.2 | mm | 0.0928 | printed | lens table of example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light starts at the pupil of the eye (surface 1), passes the first lens three times and is
  reflected at surface 8 and at surface 14. Between the two reflections the distances are negative.
- Printed image height 17.4 mm.
- Printed focal lengths of the single lenses: 147.411 and 147.411 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
