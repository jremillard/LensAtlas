# Cinema projection lens 35 mm F/1.7, example 1

- lens: US7057830B2/example-1
- source: US7057830B2
- example: Exemplary embodiment 1, Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A bright lens for projecting 35 mm film in a cinema. It has only seven single lenses, one with an
aspheric surface, and is light but still leaves room behind it for the film gate and the mirror of
the lamp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.068 | 10.521 | 1.51680/64.14 |  |
| 2 | 21.464 | 13.354 | air |  |
| 3 | -126.324 | 13.711 | 1.72916/54.65 |  |
| 4 | -52.802 | 5 | air | asphere |
| 5 | infinity | 6.089 | air | stop |
| 6 | 29.103 | 16.346 | 1.64050/60.15 |  |
| 7 | -51.643 | 4.476 | air |  |
| 8 | -29.981 | 1.8 | 1.59270/35.30 |  |
| 9 | 26.691 | 4 | air |  |
| 10 | -153.321 | 1.8 | 1.80809/22.75 |  |
| 11 | 63.875 | 1.65 | air |  |
| 12 | 169.672 | 4.8 | 1.64050/60.15 |  |
| 13 | -38.663 | 0.1 | air |  |
| 14 | 53.566 | 7 | 1.75500/52.30 |  |
| 15 | -67.549 | 31.898 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.31052E-07 | 5.2398E-10 | -1.31713E-11 | 3.19473E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | text |
| bf | distance from the last surface to the paraxial image |  | 31.898 | mm | 0.128 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 2 gives the curvature of the aspheric surface as 0.018939 without the minus sign; Table 1
  has the radius -52.802. The aspheric terms are used as printed; with the opposite signs the light
  would focus less well.
- Radii in the text are numbered 36 to 62 or 124 to 150; here they are counted from 1. The film is
  lit from behind; in the table the light comes from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
