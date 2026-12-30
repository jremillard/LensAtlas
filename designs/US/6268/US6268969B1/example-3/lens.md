# Telephoto lens with a diffractive surface, 390 mm F/2.91

- lens: US6268969B1/example-3
- source: US6268969B1
- example: Numerical example 3, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 389.988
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
| 3 | 159.485 | 22.5 | 1.51015/68.0 | element 2 |
| 4 | -690.349 | 1.39 | air |  |
| 5 | 131.363 | 15.7 | 1.48700/70.4 | element 3 |
| 6 | 540.029 | 6.05 | air |  |
| 7 | -1588.857 | 6.6 | 1.83889/42.9 | element 4 |
| 8 | 184.941 | 44.75 | air |  |
| 9 | 91.738 | 14.3 | 1.50435/68.6 | element 5 |
| 10 | 323.43 | 6.57 | air |  |
| 11 | 72.191 | 6.5 | 1.75649/33.3 | element 6 |
| 12 | 53.128 | 20.01 | air |  |
| 13 | 242.801 | 7.5 | 1.85000/23.0 | element 7 |
| 14 | -379.075 | 3.5 | 1.78390/34.4 | element 8 |
| 15 | 93.301 | 52.87 | air |  |
| 16 | 183.128 | 3 | 1.64392/32.4 | element 9 |
| 17 | 78.71 | 6.5 | 1.87376/32.9 | element 10 |
| 18 | 196.287 | 12.56 | air |  |
| 19 | infinity | 25 | air | stop |
| 20 | infinity | 2 | 1.51633/64.2 | element 11 |
| 21 | infinity | 88.43207 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -2.3125E-05 | 2.1079E-10 | -4.8078E-14 | 2.9442E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 389.988 | mm | 1.56 | printed | Numerical example 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the patent exchanges the diffractive terms and the field angles of the
  examples 3 and 4. The table of conditions gives the example with 390 mm the power 4.6250E-05 of
  the diffractive surface, which are the terms printed for the other one. With the terms as printed
  the focal lengths would be 384.2 and 295.4 mm and the pictures not sharp; exchanged, both fit. The
  field angles 6.35 and 8.46 degrees belong to 390 and 292.5 mm, as in the other examples.
- The second lens group (the cemented pair in the middle) moves toward the image to focus on near
  objects, down to 3 m. The distances for that are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
