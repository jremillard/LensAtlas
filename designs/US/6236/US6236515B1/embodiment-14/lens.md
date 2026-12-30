# Zoom lens for compact cameras, 3 elements, 36 to 67.9 mm, f/5.58 to 10.54

- lens: US6236515B1/embodiment-14
- source: US6236515B1
- example: Embodiment 14, in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 5.58 to 10.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 36 to 67.9 mm at f/5.58 to 10.54. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.58 | 21.4 | 8.05733 |
| 2 | 46 | 7.13 | 16.596 | 18.52905 |
| 3 | 67.9 | 10.54 | 11 | 41.55346 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.745 | 1.9 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 13.793 | 2.77 | air | diffractive, asphere |
| 3 | -132.219 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -9.35 | 1.53 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -12.282 | 1 | 1.493 / 58.34 | element 3, diffractive, asphere |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.38458E-04 | 3.83305E-06 | -3.10785E-07 | 4.02904E-09 | 1.7174E-10 | -4.60595E-12 |
| 2 | 0 | -4.13958E-04 | 6.69438E-06 | -3.23274E-07 | 8.38167E-09 | 0 | 0 |
| 6 | 0 | 2.65508E-04 | -5.06093E-06 | 7.02829E-08 | -2.76735E-10 | 0 | 0 |
| 7 | 0 | 1.51743E-04 | -3.03061E-06 | 3.64965E-08 | -2.14382E-10 | 6.20757E-13 | -7.75422E-16 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.000268363 | 1.37123E-05 | -2.82505E-07 | -2.59606E-09 |
| 6 | 0.000376259 | 1.88764E-06 | -7.10741E-08 | 5.06955E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 14, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 14, in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | Embodiment 14, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C6 and C8 of surface 2 and C6 of surface 6 are printed here without minus signs. The sister patent
  US6067196A prints them with minus signs, which is twice as sharp; that is used here.
- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A8 of surface 2 is printed 0.323274E-6. The same term is negative in
  embodiments 13 and 15 to 18, and only with the minus sign is the picture sharp at the last
  position.
- The table was read by an AI from the text of the patent and traced before it was taken.
