# Zoom lens for compact cameras, 2 elements, 31 to 58 mm, f/5.58 to 10.44

- lens: US6236515B1/embodiment-7
- source: US6236515B1
- example: Embodiment 7, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 58
- f_number: 5.58 to 10.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 58 mm at f/5.58 to 10.44. The table
gives 3 positions.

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
| 1 | 31 | 5.58 | 19.058 | 9.078976 |
| 2 | 42 | 7.56 | 14.806 | 20.406 |
| 3 | 58 | 10.44 | 11.5 | 36.87891 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -9.033 | 5 | 1.51728 / 69.43 | element 1, asphere |
| 4 | -6.128 | d4 | air | diffractive, asphere |
| 5 | -120.239 | 1.2 | 1.5834 / 30.23 | element 2, asphere |
| 6 | 16.89 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.07185E-03 | 6.49986E-06 | -1.26452E-05 | 1.62801E-06 | -7.18545E-08 | -7.51889E-09 | 6.32184E-10 |
| 4 | 0 | 1.61534E-04 | -3.03655E-05 | 2.41673E-06 | -7.04289E-08 | 0 | 0 | 0 |
| 5 | 0 | -5.00028E-04 | 7.45918E-06 | -6.30032E-08 | 1.73389E-09 | -3.52896E-11 | 2.4357E-13 | -3.86919E-16 |
| 6 | 0 | -6.14114E-04 | 1.00553E-05 | -8.4058E-08 | 2.48961E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.000918716 | -0.00011074 | 2.69297E-05 | -3.46183E-06 | 2.49079E-07 | -1.05591E-08 | 2.15386E-10 |
| 6 | 0.00218586 | 1.75186E-05 | -1.16067E-06 | 2.93036E-08 | -3.71407E-10 | 2.32601E-12 | -5.7471E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 7, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 7, in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | Embodiment 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
