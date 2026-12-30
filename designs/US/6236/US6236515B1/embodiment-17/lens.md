# Zoom lens for compact cameras, 3 elements, 36 to 68 mm, f/5.75 to 10.87

- lens: US6236515B1/embodiment-17
- source: US6236515B1
- example: Embodiment 17, in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 5.75 to 10.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/5.75 to 10.87. The table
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
| 1 | 36 | 5.75 | 22.777 | 8.077038 |
| 2 | 46 | 7.35 | 17.336 | 19.42835 |
| 3 | 68 | 10.87 | 11 | 44.39816 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103.503 | 2.365 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 23.51 | 1 | air | asphere |
| 3 | 240.314 | 3.433 | 1.493 / 58.34 | element 2 |
| 4 | -8.507 | 1.53 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -13.35 | 1 | 1.493 / 58.34 | element 3, diffractive, asphere |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.52518E-04 | 1.79885E-05 | -1.55255E-06 | 6.28122E-08 | -1.0384E-09 | 6.76065E-14 |
| 2 | 0 | -5.54868E-04 | 2.00155E-05 | -1.07505E-06 | 3.06323E-08 | 0 | 0 |
| 6 | 0 | 2.74483E-04 | -6.00937E-06 | 7.12624E-08 | -2.63854E-10 | 0 | 0 |
| 7 | 0 | 1.76926E-04 | -3.73239E-06 | 4.18494E-08 | -2.35231E-10 | 6.52573E-13 | -7.50393E-16 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 6 | 0.000306284 | 2.96471E-06 | -2.41019E-08 | 2.16855E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 17, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 17, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 17, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C4 of surface 6 is printed here as 0.296471E-6. The sister patent US6067196A prints E-5, as in the
  sister examples; it is used here.
- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
