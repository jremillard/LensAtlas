# Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres

- lens: US5050973A/embodiment-6
- source: US5050973A
- example: Embodiment 6, in text.md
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

- Object at a distance of 284.13 from surface 1.
- Stop: surface 5.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.451 | 4.65 | 1.69350 / 50.3 | asphere |
| 2 | 55.967 | 0.15 | air | asphere |
| 3 | 30.302 | 2.87 | 1.75690 / 29.7 | asphere |
| 4 | 21.162 | 8.07 | air | asphere |
| 5 | infinity | 8.07 | air | stop |
| 6 | -21.162 | 2.87 | 1.75690 / 29.7 | asphere |
| 7 | -30.302 | 0.15 | air | asphere |
| 8 | -55.967 | 4.65 | 1.69350 / 50.3 | asphere |
| 9 | -29.451 | 284.13 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1037E-07 | -6.0344E-10 | 2.5438E-11 | -1.9565E-13 | 9.3704E-16 | -2.2208E-18 |
| 2 | 0 | -1.8057E-07 | -8.2853E-11 | 8.9313E-12 | -5.6667E-14 | -1.754E-16 | 0 |
| 3 | 0 | 2.2791E-07 | -6.4818E-10 | -4.8769E-12 | 6.8502E-14 | 0 | 0 |
| 4 | 0 | -6.9318E-08 | 2.5718E-10 | 8.2041E-12 | 1.0183E-13 | 6.3585E-16 | 0 |
| 6 | 0 | 6.9318E-08 | -2.5718E-10 | -8.2041E-12 | -1.0183E-13 | -6.3585E-16 | 0 |
| 7 | 0 | -2.2791E-07 | 6.4818E-10 | 4.8769E-12 | -6.8502E-14 | 0 | 0 |
| 8 | 0 | 1.8057E-07 | 8.2853E-11 | -8.9313E-12 | 5.6667E-14 | 1.754E-16 | 0 |
| 9 | 0 | 1.1037E-07 | 6.0344E-10 | -2.5438E-11 | 1.9565E-13 | -9.3704E-16 | 2.2208E-18 |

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
