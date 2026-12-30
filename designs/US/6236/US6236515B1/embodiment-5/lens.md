# Zoom lens for compact cameras, 2 elements, 31 to 52 mm, f/5.87 to 9.18

- lens: US6236515B1/embodiment-5
- source: US6236515B1
- example: Embodiment 5, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 52
- f_number: 5.87 to 9.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 52 mm at f/5.87 to 9.18. The table gives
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
| 1 | 31 | 5.87 | 19.747 | 9.125865 |
| 2 | 42 | 7.95 | 13.555 | 23.21318 |
| 3 | 52 | 9.18 | 10.2 | 36.01683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.8 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -10.097 | 4.505 | 1.5168 / 64.2 | element 1, asphere |
| 4 | -6.51 | d4 | air | diffractive, asphere |
| 5 | 214.183 | 1.2 | 1.58913 / 61.25 | element 2, asphere |
| 6 | 16.61 | d6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -8.69665E-04 | -4.94222E-05 | 2.28572E-06 | -1.85887E-07 | -3.86667E-08 | 8.89596E-09 | -5.22065E-10 |
| 4 | 0 | -2.74223E-05 | -2.86911E-05 | 3.17969E-06 | -1.21917E-07 | 0 | 0 | 0 |
| 5 | 0 | -4.36338E-04 | 3.50451E-06 | 3.02069E-08 | -5.60341E-10 | -9.24346E-12 | 1.9773E-13 | -8.82516E-16 |
| 6 | 0 | -5.10807E-04 | 6.19894E-06 | -4.22271E-08 | 5.38636E-11 | -2.992E-13 | 1.26679E-14 | -5.50742E-17 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.000663605 | -4.28927E-05 | 1.98301E-05 | -3.74353E-06 | 3.27172E-07 | -1.53582E-08 | 3.33884E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 5, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 5, in text.md |
| f_3 | focal length | position 3 | 52 | mm | 0.208 | printed | Embodiment 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
