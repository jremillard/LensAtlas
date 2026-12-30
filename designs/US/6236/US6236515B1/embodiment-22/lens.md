# Zoom lens for compact cameras, 5 elements, 22.7 to 85 mm, f/6 to 11.1

- lens: US6236515B1/embodiment-22
- source: US6236515B1
- example: Embodiment 22, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 85
- f_number: 6 to 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 22.7 to 85 mm at f/6 to 11.1. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 22.7 | 6 | 2.957 | 8.089 | 7.001074 |
| 2 | 42.6 | 8.3 | 6.902 | 4.144 | 22.28888 |
| 3 | 85 | 11.1 | 9.446 | 1.6 | 54.44713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38 | 1 | 1.84666 / 23.83 | element 1 |
| 2 | -75.979 | 0.1 | air |  |
| 3 | 9.264 | 2.204 | 1.48749 / 70.44 | element 2 |
| 4 | 20.476 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | infinity | 1.05 | 1.522 / 52.2 | element 3, asphere |
| 7 | 18.233 | 1.3 | air | asphere |
| 8 | -29.211 | 2.2 | 1.6779 / 55.52 | element 4 |
| 9 | -6.466 | d9 | air |  |
| 10 | -13.722 | 0.95 | 1.76743 / 49.48 | element 5, diffractive, asphere |
| 11 | 42 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.387E-03 | -1.7248E-04 | 2.7765E-05 | -3.1158E-06 | 1.3411E-07 | 0 | 0 |
| 7 | 0 | -1.0194E-03 | -1.6281E-04 | 3.0729E-05 | -2.992E-06 | 1.2008E-07 | 0 | 0 |
| 10 | -14.7218 | -8.7668E-04 | 2.2263E-05 | -3.3997E-07 | 2.2078E-09 | 1.2575E-10 | -1.0343E-12 | 3.4528E-15 |
| 11 | 0 | -2.0715E-04 | -6.9046E-07 | 2.2862E-07 | -7.7305E-09 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | 0.000546733 | -5.00338E-05 | 1.37714E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | Embodiment 22, in text.md |
| f_2 | focal length | position 2 | 42.6 | mm | 0.17 | printed | Embodiment 22, in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Embodiment 22, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A6 of surface 6 is printed 0.17248E-03. The sister embodiment 24 has
  -0.16995E-03, and only with the minus sign is the picture sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
