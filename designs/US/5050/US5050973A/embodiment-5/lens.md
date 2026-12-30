# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-5
- source: US5050973A
- example: Embodiment 5, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 150
- f_number: 7
- half_field_deg: 26.5
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine, by Minolta. Four lenses stand symmetrically about the stop. All eight
surfaces are aspheric, which makes the lens shorter than older ones of the same kind. From the
patent "Symmetrical lens system for use in copying machine".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 279.944 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.451 | 5.55 | 1.67100 / 51.7 | asphere |
| 2 | 63.617 | 0.2 | air | asphere |
| 3 | 32.995 | 3.34 | 1.75690 / 31.8 | asphere |
| 4 | 21.544 | 9.83 | air | asphere |
| 5 | infinity | 9.83 | air | stop |
| 6 | -21.544 | 3.34 | 1.75690 / 31.8 | asphere |
| 7 | -32.995 | 0.2 | air | asphere |
| 8 | -63.617 | 5.55 | 1.67100 / 51.7 | asphere |
| 9 | -29.451 | 279.944 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6257E-07 | -1.5118E-09 | 2.122E-11 | -1.6484E-13 | 9.3704E-16 | -2.2208E-18 |
| 2 | 0 | -1.1406E-07 | -1.0104E-10 | 8.6071E-12 | 3.4449E-14 | -4.1464E-16 | 0 |
| 3 | 0 | 1.7219E-07 | -5.3688E-10 | -3.052E-12 | 4.011E-14 | 0 | 0 |
| 4 | 0 | -2.9519E-08 | -2.7062E-10 | 2.111E-12 | 7.0551E-14 | 1.9574E-16 | 0 |
| 6 | 0 | 2.9519E-08 | 2.7062E-10 | -2.111E-12 | -7.0551E-14 | -1.9574E-16 | 0 |
| 7 | 0 | -1.7219E-07 | 5.3688E-10 | 3.052E-12 | -4.011E-14 | 0 | 0 |
| 8 | 0 | 1.1406E-07 | 1.0104E-10 | -8.6071E-12 | -3.4449E-14 | 4.1464E-16 | 0 |
| 9 | 0 | 1.6257E-07 | 1.5118E-09 | -2.122E-11 | 1.6484E-13 | -9.3704E-16 | 2.2208E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. They are calculated for a magnification of -1, at
  which the patent shows the curves.
- The aspheric coefficients of the two halves have opposite signs, as they must.
- The table was read by an AI from the text of the patent and traced before it was taken.
