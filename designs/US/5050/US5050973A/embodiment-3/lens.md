# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-3
- source: US5050973A
- example: Embodiment 3, in text.md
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

A lens for a copying machine, by Minolta. Four lenses stand symmetrically about the stop. The inner
surface of each outer lens is aspheric, which makes the lens shorter than older ones of the same
kind. From the patent "Symmetrical lens system for use in copying machine".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 283.12 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.279 | 5.3 | 1.62135 / 61.3 |  |
| 2 | 59.6 | 0.5 | air | asphere |
| 3 | 24.283 | 3.22 | 1.75000 / 25.1 |  |
| 4 | 19.571 | 7.52 | air |  |
| 5 | infinity | 7.52 | air | stop |
| 6 | -19.571 | 3.22 | 1.75000 / 25.1 |  |
| 7 | -24.283 | 0.5 | air |  |
| 8 | -59.6 | 5.3 | 1.62135 / 61.3 | asphere |
| 9 | -34.279 | 283.12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.0265E-06 | -1.4379E-09 | 8.2335E-12 | -7.051E-14 | 2.5103E-16 | -2.0137E-18 | 5.8398E-21 |
| 8 | 0 | 1.0265E-06 | 1.4379E-09 | -8.2335E-12 | 7.051E-14 | -2.5103E-16 | 2.0137E-18 | -5.8398E-21 |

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
- The patent prints r7 = -34.279, the value of r8. The lens is symmetric, so r7 = -r2 = -59.600.
  Only this gives the printed focal length.
- The patent prints A4 of surface r2 as -0.10265 x 10^-15, but +0.10265 x 10^-5 for r7. The lens is
  symmetric, so the exponent is -5.
- The table was read by an AI from the text of the patent and traced before it was taken.
