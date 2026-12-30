# Zoom lens for compact cameras, 2 elements, 31 to 58 mm, f/5.34 to 10

- lens: US6236515B1/embodiment-6
- source: US6236515B1
- example: Embodiment 6, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 58
- f_number: 5.34 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 58 mm at f/5.34 to 10. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 + C14 r^14 in mm at the design wavelength of 587.6 nm, first order. At another wavelength
  λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 31 | 5.34 | 18.984 | 9.08262 |
| 2 | 42 | 7.24 | 14.774 | 20.30083 |
| 3 | 58 | 10 | 11.5 | 36.61846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -8.826 | 5 | 1.4914 / 57.82 | element 1, asphere |
| 4 | -5.973 | d4 | air | diffractive, asphere |
| 5 | 3231.825 | 1.2 | 1.5834 / 30.23 | element 2, asphere |
| 6 | 14.647 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.11337E-03 | -2.89599E-06 | -1.02951E-05 | 1.358E-06 | -6.39427E-08 | -7.51889E-09 | 6.32184E-10 |
| 4 | 0 | -5.05578E-05 | 1.61063E-05 | -1.34308E-06 | 3.83076E-08 | 0 | 0 | 0 |
| 5 | 0 | -5.79337E-04 | 1.02326E-05 | -1.45037E-07 | 3.34314E-09 | -5.91355E-11 | 5.0299E-13 | -1.57381E-15 |
| 6 | 0 | -6.76717E-04 | 1.00777E-05 | -8.10167E-08 | 2.50979E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.00139457 | 1.06953E-05 | -1.0792E-07 | -4.46277E-07 | 4.59083E-08 | -1.32545E-09 | -2.86015E-12 |
| 6 | 0.00234512 | -1.29545E-05 | 4.9572E-07 | -1.24741E-08 | 1.41972E-10 | -6.7232E-13 | 8.80946E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 6, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 6, in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | Embodiment 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** the radius of surface 4 is printed -5.937. With -5.973 the focal lengths
  of positions 1 and 2 are right within 0.06 %, with the printed number they are 3 to 4 % too short.
- **Misprint corrected:** the last focal length is printed 60.0. The table gives 57.96, and the
  printed F-numbers fit 58.0 (one fixed stop: f/F = 5.8 at all positions).
- The table was read by an AI from the text of the patent and traced before it was taken.
