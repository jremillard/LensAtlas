# Telephoto lens with a diffractive surface, 8 elements, 585 mm, f/4.12

- lens: US6268969B1/example-2
- source: US6268969B1
- example: Example 2, in text.md
- type: telephoto lens
- elements: 8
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

A long telephoto lens by Canon. A ring pattern on the back of a flat plate in front bends the light
by diffraction and corrects the colors, so that no fluorite is needed. 8 elements, all surfaces
spherical. The last plate is a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.5 | 1.45867 / 67.9 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 184.16 | 25 | 1.51633 / 64.2 | element 2 |
| 4 | -584.658 | 3.94 | air |  |
| 5 | 225.61 | 14.61 | 1.51633 / 64.2 | element 3 |
| 6 | 1433.116 | 10.92 | air |  |
| 7 | -567.224 | 7 | 1.80656 / 37.7 | element 4 |
| 8 | 268.227 | 124.53 | air |  |
| 9 | 108.895 | 10.8 | 1.51633 / 64.2 | element 5 |
| 10 | 499.231 | 0.15 | air |  |
| 11 | 69.08 | 5 | 1.63138 / 33.5 | element 6 |
| 12 | 57.497 | 33.43 | air |  |
| 13 | 257.06 | 6 | 1.85000 / 23.0 | element 7 |
| 14 | -645.982 | 2.8 | 1.85339 / 43.1 | element 8 |
| 15 | 106.748 | 53.07 | air |  |
| 16 | infinity | 27.76 | air | stop |
| 17 | infinity | 2 | 1.51633 / 64.2 | filter or cover plate |
| 18 | infinity | 134.4463 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -1.8736E-05 | 9.8274E-11 | -1.8124E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585 | mm | 2.34 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the diffractive surface (C2 = -1.8736E-05) the calculated focal length is 584.93 mm; without
  it the lens would be much longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
