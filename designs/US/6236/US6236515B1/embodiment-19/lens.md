# Zoom lens for compact cameras, 3 elements, 36 to 68 mm, f/6.04 to 11.42

- lens: US6236515B1/embodiment-19
- source: US6236515B1
- example: Embodiment 19, in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 6.04 to 11.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/6.04 to 11.42. The table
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d7 |
|---|---|---|---|---|
| 1 | 36 | 6.04 | 17.633 | 9.803257 |
| 2 | 46 | 7.72 | 10.412 | 23.38612 |
| 3 | 68 | 11.42 | 2 | 53.27714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.777 | 5.736 | 1.51178 / 69.07 | element 1, asphere |
| 2 | -8.974 | 2 | air | diffractive, asphere |
| 3 | infinity | d3 | air | stop |
| 4 | -63.02 | 3.5 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -16.846 | 2.5 | air | asphere |
| 6 | -13.072 | 1 | 1.70154 / 41.15 | element 3 |
| 7 | -1836.058 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.0681E-04 | 7.8945E-06 | -1.51723E-06 | 1.16596E-07 | -7.06037E-10 | -2.20494E-10 | 0 |
| 2 | 0 | -1.56896E-04 | 8.52515E-06 | -4.25178E-07 | 1.09571E-08 | 0 | 0 | 0 |
| 4 | 0 | -6.93937E-05 | 5.45272E-06 | -2.19136E-07 | 2.58014E-09 | 4.45085E-12 | -2.14069E-13 | 7.47946E-16 |
| 5 | 0 | -7.49983E-05 | 1.35208E-06 | 2.07437E-08 | -2.5962E-09 | 4.41162E-11 | -2.18639E-13 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.000929904 | 9.44877E-06 | -1.77246E-07 | -1.04687E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 19, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 19, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 19, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
