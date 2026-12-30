# Telephoto lens with a diffractive surface, 390 mm F/2.91

- lens: US6268969B1/example-7
- source: US6268969B1
- example: Numerical example 7, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 389.998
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is the power
  of r.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.175 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.3 | 1.51633/64.1 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 162.526 | 22.5 | 1.51823/59.0 | element 2 |
| 4 | -637.861 | 0.9 | air |  |
| 5 | 132.222 | 15.7 | 1.50137/56.4 | element 3 |
| 6 | 561.248 | 5.48 | air |  |
| 7 | -1421.03 | 6.6 | 1.81274/36.3 | element 4 |
| 8 | 183.908 | 39.41 | air |  |
| 9 | 92.593 | 14.3 | 1.48700/70.4 | element 5 |
| 10 | 355.839 | 4.4 | air |  |
| 11 | 74.407 | 6.5 | 1.67681/29.9 | element 6 |
| 12 | 54.01 | 18.75 | air |  |
| 13 | 365.814 | 7.5 | 1.85000/23.0 | element 7 |
| 14 | -222.882 | 3.5 | 1.79168/34.1 | element 8 |
| 15 | 101.096 | 60.4 | air |  |
| 16 | 923.368 | 3 | 1.54224/47.2 | element 9 |
| 17 | 112.581 | 6.5 | 1.88500/41.0 | element 10 |
| 18 | 753.908 | 20.78 | air |  |
| 19 | infinity | 25 | air | stop |
| 20 | infinity | 2 | 1.51633/64.2 | element 11 |
| 21 | infinity | 88.47267 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -2.195E-05 | 2.2712E-10 | -4.401E-14 | 2.8811E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 389.998 | mm | 1.56 | printed | Numerical example 7, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second lens group (the cemented pair in the middle) moves toward the image to focus on near
  objects, down to 4 m. The distances for that are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
