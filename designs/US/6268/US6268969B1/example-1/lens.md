# Telephoto lens with a diffractive surface, 390 mm F/2.91

- lens: US6268969B1/example-1
- source: US6268969B1
- example: Numerical example 1, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.0
- f_number: 2.91
- half_field_deg: 3.175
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A negative
  C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power of r.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.175 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.7 | 1.45867/67.9 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 160.719 | 23 | 1.51633/64.2 | element 2 |
| 4 | -669.066 | 1.09 | air |  |
| 5 | 131.417 | 16 | 1.51633/64.2 | element 3 |
| 6 | 541.953 | 5.89 | air |  |
| 7 | -1579.038 | 7 | 1.83170/37.0 | element 4 |
| 8 | 184.386 | 40.19 | air |  |
| 9 | 92.935 | 14.5 | 1.51633/64.2 | element 5 |
| 10 | 326.653 | 3.97 | air |  |
| 11 | 69.383 | 6.5 | 1.77154/32.1 | element 6 |
| 12 | 52.352 | 18.12 | air |  |
| 13 | 286.035 | 7.5 | 1.85000/23.0 | element 7 |
| 14 | -252.113 | 3.5 | 1.79541/34.4 | element 8 |
| 15 | 94.805 | 34.02 | air |  |
| 16 | 370.404 | 3 | 1.71909/28.3 | element 9 |
| 17 | 137.065 | 6.5 | 1.86089/26.8 | element 10 |
| 18 | 600.357 | 26.36 | air |  |
| 19 | infinity | 25 | air | stop |
| 20 | infinity | 2 | 1.51633/64.2 | element 11 |
| 21 | infinity | 88.45424 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -2.4877E-05 | 2.6305E-10 | -5.5461E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 390 | mm | 1.56 | printed | Numerical example 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second lens group (the cemented pair in the middle) moves toward the image to focus on near
  objects, down to 4 m. The distances for that are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
