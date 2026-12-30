# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-7
- source: US5050973A
- example: Embodiment 7, in text.md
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

- Object at a distance of 287.245 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.381 | 4.22 | 1.69350 / 51.8 | asphere |
| 2 | 60.36 | 0.15 | air | asphere |
| 3 | 31.071 | 3.21 | 1.75690 / 29.7 | asphere |
| 4 | 21.975 | 5.99 | air | asphere |
| 5 | infinity | 5.99 | air | stop |
| 6 | -21.975 | 3.21 | 1.75690 / 29.7 | asphere |
| 7 | -31.071 | 0.15 | air | asphere |
| 8 | -60.36 | 4.22 | 1.69350 / 51.8 | asphere |
| 9 | -31.381 | 287.245 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.7454E-08 | 1.7016E-10 | 2.7351E-11 | -1.6079E-13 | 9.3704E-16 | -2.2208E-18 |
| 2 | 0 | -2.1518E-07 | -1.2514E-10 | 1.1352E-11 | -5.6121E-14 | -6.7068E-17 | 0 |
| 3 | 0 | 2.5249E-07 | -7.0953E-10 | -8.433E-12 | 7.5238E-14 | 0 | 0 |
| 4 | 0 | -8.8133E-08 | 5.3568E-10 | 1.3181E-11 | 1.3875E-13 | 7.4276E-16 | 0 |
| 6 | 0 | 8.8133E-08 | -5.3568E-10 | -1.3181E-11 | -1.3875E-13 | -7.4276E-16 | 0 |
| 7 | 0 | -2.5249E-07 | 7.0953E-10 | 8.4003E-12 | -7.5238E-14 | 0 | 0 |
| 8 | 0 | 2.1518E-07 | 1.2514E-10 | -1.1352E-11 | 5.6121E-14 | 6.7068E-17 | 0 |
| 9 | 0 | 8.7454E-08 | -1.7016E-10 | -2.7351E-11 | 1.6079E-13 | -9.3704E-16 | 2.2208E-18 |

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
- The patent prints A14 of r1 with a plus sign, as for r8. The lens is symmetric, and embodiments 5
  and 6 have the same number with a minus sign for r1. So it is minus.
- A8 is printed as 0.84330 x 10^-11 for r3 and 0.84003 x 10^-11 for r6. One of them has two digits
  swapped. Both are kept, the difference is below 0.01 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
