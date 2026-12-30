# Catadioptric lens, 11 elements, 6.21 mm, f/2

- lens: US12710628B2/example-4
- source: US12710628B2
- example: Example 4, in text.md
- type: catadioptric lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.21
- f_number: 2
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: AI

## Description

A catadioptric lens by Canon from a patent on bright imaging lenses with a folded beam. It has 11
elements and 5 aspheric surfaces. The light is folded between a half mirror and a second mirror
face. The focal length is 6.21 mm at f/2, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 50.186 | 2.2 | 1.72916 / 54.7 | element 1 |
| 2 | sphere | 13.491 | 5.81 | air |  |
| 3 | sphere | 23.081 | 1.5 | 1.72916 / 54.7 | element 2 |
| 4 | sphere | 8.511 | 6.82 | air |  |
| 5 | even asphere | -22.785 | 1.52 | 1.5316 / 55.8 | element 3 |
| 6 | even asphere | 17.057 | 0.52 | air |  |
| 7 | sphere | 17.659 | 3.21 | 1.8081 / 22.8 | element 4 |
| 8 | sphere | -36.916 | 4.94 | air |  |
| 9 | sphere | infinity | 1.64 | air |  |
| 10 | sphere | 13.259 | 3.16 | 1.497 / 81.5 | element 5 |
| 11 | sphere | -17.587 | 0.82 | air |  |
| 12 | sphere | -17.1 | 1.05 | 1.92286 / 18.9 | element 6 |
| 13 | sphere | infinity | 1.1 | air |  |
| 14 | even asphere | -296.941 | -1.1 | mirror | element 7 |
| 15 | sphere | infinity | 1.1 | mirror | element 8 |
| 16 | even asphere | -296.941 | 1.41 | 1.59201 / 67 | element 9 |
| 17 | even asphere | -74.408 | 0.7 | air |  |
| 18 | sphere | 61.343 | 5.78 | 1.497 / 81.5 | element 10 |
| 19 | sphere | -12.256 | 0.6 | air |  |
| 20 | sphere | 57.193 | 2.2 | 1.497 / 81.5 | element 11 |
| 21 | sphere | -219.428 | 13.6 | air | to the image |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 9.41582E-05 | 1.58368E-06 | -1.22848E-07 | 2.37154E-09 | -1.69053E-11 |
| 6 | 0 | 1.88314E-06 | 4.96667E-06 | -3.28152E-07 | 7.32711E-09 | -6.13397E-11 |
| 14 | 0 | 2.42656E-05 | 2.89608E-07 | 8.2364E-09 | -1.25973E-09 | 2.8374E-11 |
| 16 | 0 | 2.42656E-05 | 2.89608E-07 | 8.2364E-09 | -1.25973E-09 | 2.8374E-11 |
| 17 | 0 | 1.8657E-04 | 7.03375E-07 | -3.75096E-09 | -4.2187E-10 | 9.23085E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.21 | mm | 0.0248 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 13.6 | mm | 0.054 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
