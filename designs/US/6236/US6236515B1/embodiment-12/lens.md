# Zoom lens for compact cameras, 4 elements, 39 to 126.1 mm, f/3.64 to 11.77

- lens: US6236515B1/embodiment-12
- source: US6236515B1
- example: Embodiment 12, in text.md
- type: zoom lens for compact cameras
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 126.1
- f_number: 3.64 to 11.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39 to 126.1 mm at f/3.64 to 11.77. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 in mm at the design wavelength of 587.6 nm, first order. At another wavelength λ the path
  is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 39 | 3.64 | 16.257 | 8.598113 |
| 2 | 75 | 7 | 6.488 | 39.68241 |
| 3 | 126.1 | 11.77 | 2.2 | 83.79796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.614 | 2.348 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 24.735 | 3.894 | air | asphere |
| 3 | -64.015 | 3.3 | 1.58144 / 40.83 | element 2 |
| 4 | -12.66 | 1.7 | air | diffractive |
| 5 | infinity | d5 | air | stop |
| 6 | -384.511 | 3.2 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -27.851 | 3.55 | air | asphere |
| 8 | -11.978 | 1 | 1.80518 / 25.43 | element 4 |
| 9 | -75.583 | d9 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.21481E-04 | -1.82011E-06 | -2.30964E-09 | -5.55286E-10 | 1.37E-11 | 0 |
| 2 | 0 | -1.64351E-04 | -2.15286E-06 | 1.3895E-08 | -1.13309E-10 | 7.87022E-12 | 0 |
| 6 | 0 | 4.88983E-05 | 2.21301E-06 | -1.00499E-07 | 1.85369E-09 | -1.53753E-11 | 5.30171E-14 |
| 7 | 0 | -6.39356E-06 | 2.37182E-06 | -1.05632E-07 | 1.73575E-09 | -1.38838E-11 | 4.96907E-14 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -0.0012 | 2.67114E-06 | 5.72067E-08 | 6.50686E-10 | 3.39992E-11 | -1.75055E-12 |
| 9 | 0.00267414 | -1.51264E-05 | 1.951E-07 | -1.86834E-09 | 7.6836E-12 | -6.18651E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 12, in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Embodiment 12, in text.md |
| f_3 | focal length | position 3 | 126.1 | mm | 0.504 | printed | Embodiment 12, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
