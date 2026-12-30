# Zoom lens for compact cameras, 2 elements, 31 to 58 mm, f/5.37 to 10.4

- lens: US6236515B1/embodiment-1
- source: US6236515B1
- example: Embodiment 1, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 58
- f_number: 5.37 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 58 mm at f/5.37 to 10.4. The table gives
3 positions.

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
| 1 | 31 | 5.37 | 18.996 | 9.092445 |
| 2 | 42 | 7.27 | 13.372 | 22.07645 |
| 3 | 58 | 10.4 | 9 | 40.9623 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -11.393 | 5 | 1.51728 / 69.43 | element 1, asphere |
| 4 | -6.967 | d4 | air | diffractive, asphere |
| 5 | 46.296 | 2.067 | 1.744 / 44.93 | element 2, asphere |
| 6 | 14.738 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -8.71771E-04 | 3.52903E-05 | -1.96982E-05 | 2.81438E-06 | -1.31353E-07 | -7.51889E-09 | 6.32184E-10 |
| 4 | 0 | -2.29803E-05 | -1.20535E-05 | 5.48957E-07 | -1.44025E-08 | 0 | 0 | 0 |
| 5 | 0 | -4.46217E-04 | 2.03439E-06 | 2.44377E-08 | 3.96291E-10 | -2.24579E-11 | 2.53395E-13 | -8.99427E-16 |
| 6 | 0 | -5.74988E-04 | 6.07506E-06 | -4.25041E-08 | 1.22232E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.000935212 | -5.29903E-05 | 1.53323E-05 | -2.86829E-06 | 3.04137E-07 | -1.66644E-08 | 3.63853E-10 |
| 6 | 0.00113616 | 9.77033E-06 | -7.24598E-07 | 2.07677E-08 | -2.94173E-10 | 2.01337E-12 | -5.31185E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 1, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 1, in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | Embodiment 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
