# Telephoto lens with a diffractive surface, 293 mm F/2.91

- lens: US6268969B1/example-4
- source: US6268969B1
- example: Numerical example 4, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.506
- f_number: 2.91
- half_field_deg: 4.23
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.45867/67.9 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 120.922 | 16.5 | 1.51633/64.2 | element 2 |
| 4 | -712.166 | 1.36 | air |  |
| 5 | 102.601 | 15.16 | 1.51633/64.2 | element 3 |
| 6 | -721.27 | 1.86 | air |  |
| 7 | -492.775 | 4.5 | 1.82739/30.7 | element 4 |
| 8 | 259.377 | 26.36 | air |  |
| 9 | 57.444 | 5 | 1.63981/40.7 | element 5 |
| 10 | 46.599 | 15.47 | air |  |
| 11 | -321.564 | 5.3 | 1.85000/23.0 | element 6 |
| 12 | -103.619 | 3.2 | 1.61666/42.6 | element 7 |
| 13 | 83.998 | 33.99 | air |  |
| 14 | 1109.063 | 2.5 | 1.52539/53.0 | element 8 |
| 15 | 127.516 | 5.7 | 1.63751/58.7 | element 9 |
| 16 | -209.995 | 3 | air |  |
| 17 | infinity | 33.5 | air | stop |
| 18 | infinity | 2 | 1.51633/64.2 | element 10 |
| 19 | infinity | 87.63877 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -3.76E-05 | 2.017E-09 | -3.038E-13 | 8.1254E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 292.506 | mm | 1.17 | printed | Numerical example 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the patent exchanges the diffractive terms and the field angles of the
  examples 3 and 4. The table of conditions gives the example with 390 mm the power 4.6250E-05 of
  the diffractive surface, which are the terms printed for the other one. With the terms as printed
  the focal lengths would be 384.2 and 295.4 mm and the pictures not sharp; exchanged, both fit. The
  field angles 6.35 and 8.46 degrees belong to 390 and 292.5 mm, as in the other examples.
- The second lens group (the cemented pair in the middle) moves toward the image to focus on near
  objects, down to 4 m. The distances for that are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
