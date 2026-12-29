# Cinema projection lens 47.5 mm F/1.7, example 2

- lens: US7057830B2/example-2
- source: US7057830B2
- example: Exemplary embodiment 2, Table 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 47.5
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
| 1 | -784.753 | 3.5 | 1.51680/64.14 |  |
| 2 | 37.095 | 16.09 | air |  |
| 3 | 1219.347 | 10.16 | 1.72916/54.65 |  |
| 4 | -73.026 | 6 | air | asphere |
| 5 | infinity | 11.797 | air | stop |
| 6 | 35.655 | 21.73 | 1.64050/60.15 |  |
| 7 | -66.489 | 4.056 | air |  |
| 8 | -42.288 | 2 | 1.59270/35.30 |  |
| 9 | 28.976 | 6.48 | air |  |
| 10 | -142.587 | 2 | 1.80809/22.75 |  |
| 11 | 85.779 | 2.16 | air |  |
| 12 | 352.026 | 7.57 | 1.64050/60.15 |  |
| 13 | -52.233 | 0.1 | air |  |
| 14 | 65.539 | 8.3 | 1.75500/52.30 |  |
| 15 | -81.787 | 40.002 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.01508E-08 | 5.65724E-10 | -2.23813E-12 | 3.30861E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 47.5 | mm | 0.19 | printed | text |
| bf | distance from the last surface to the paraxial image |  | 40.002 | mm | 0.16 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints: the patent prints the indices 1.51880, 1.732916 and 1.644050 for the first three
  lenses. The Abbe numbers 64.14, 54.65 and 60.15 and the first example show that 1.51680, 1.72916
  and 1.64050 are meant. With them the focal length is 47.47 and the back focus 40.01 (printed 47.5
  and 40.002), without them 47.22 and 39.45.
- The patent calls one aspheric term A_9; it is A_8.
- Radii in the text are numbered 36 to 62 or 124 to 150; here they are counted from 1. The film is
  lit from behind; in the table the light comes from the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
