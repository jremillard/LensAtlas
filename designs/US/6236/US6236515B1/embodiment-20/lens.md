# Zoom lens for compact cameras, 3 elements, 36 to 68 mm, f/6.04 to 11.4

- lens: US6236515B1/embodiment-20
- source: US6236515B1
- example: Embodiment 20, in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 6.04 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/6.04 to 11.4. The table gives
3 positions.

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
| 1 | 36 | 6.04 | 16.335 | 10.51012 |
| 2 | 46 | 7.72 | 9.712 | 23.90015 |
| 3 | 68 | 11.4 | 2 | 53.35043 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.601 | 5.603 | 1.5251 / 56.38 | element 1, asphere |
| 2 | -8.929 | 2 | air | diffractive, asphere |
| 3 | infinity | d3 | air | stop |
| 4 | -43.567 | 3.5 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -15.754 | 2.563 | air | asphere |
| 6 | -12.487 | 1 | 1.70154 / 41.15 | element 3 |
| 7 | -200.13 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.275E-04 | 6.1956E-06 | -7.74378E-07 | 2.9274E-08 | 2.36962E-09 | -2.20494E-10 | 0 |
| 2 | 0 | -1.35035E-04 | 5.02407E-06 | -2.5018E-07 | 8.35102E-09 | 0 | 0 | 0 |
| 4 | 0 | -6.06687E-05 | 5.75569E-06 | -3.30651E-07 | 5.73424E-09 | -2.61719E-11 | -1.0815E-13 | 5.13656E-16 |
| 5 | 0 | -8.04087E-05 | 2.2237E-06 | -1.82096E-08 | -2.71279E-09 | 5.83952E-11 | -3.29099E-13 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.00111435 | 3.56259E-06 | 6.25222E-07 | -4.67672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 20, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 20, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 20, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
