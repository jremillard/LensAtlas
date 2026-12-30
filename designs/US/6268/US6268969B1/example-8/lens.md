# Telephoto lens with a diffractive surface, 585 mm F/4.12

- lens: US6268969B1/example-8
- source: US6268969B1
- example: Numerical example 8, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585.0
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens for a 35 mm camera, by Canon. A thin plate at the front has fine rings on its
back (a diffractive surface). They bend red light more than blue light, the opposite of glass, and
so remove the color errors that are left over.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power
  of r.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.51633/64.1 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 188.883 | 24.5 | 1.51823/59.0 | element 2 |
| 4 | -541.325 | 3.7 | air |  |
| 5 | 228.625 | 14 | 1.51112/60.5 | element 3 |
| 6 | 1667.988 | 10.12 | air |  |
| 7 | -541.274 | 6.5 | 1.78813/34.9 | element 4 |
| 8 | 270.504 | 128.24 | air |  |
| 9 | 100.617 | 10.8 | 1.48700/70.4 | element 5 |
| 10 | 478.068 | 0.15 | air |  |
| 11 | 70.049 | 5.5 | 1.58574/38.8 | element 6 |
| 12 | 56.777 | 32.5 | air |  |
| 13 | 242.722 | 5.5 | 1.85000/23.0 | element 7 |
| 14 | -743.445 | 2.8 | 1.84379/43.9 | element 8 |
| 15 | 101.782 | 53.44 | air |  |
| 16 | infinity | 27.9 | air | stop |
| 17 | infinity | 2 | 1.51633/64.2 | element 9 |
| 18 | infinity | 134.3443 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -1.7925E-05 | 1.3699E-10 | -1.7985E-14 | 4.8512E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 585 | mm | 2.34 | printed | Numerical example 8, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C1 of the diffractive surface is printed as 1.7925E-05 without its minus sign.
  The table of conditions prints a positive power for this surface (3.5850E-05), which needs a
  negative C1, and only with it the focal length comes out as printed.
- The second lens group (the cemented pair in the middle) moves toward the image to focus on near
  objects, down to 6 m. The distances for that are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
