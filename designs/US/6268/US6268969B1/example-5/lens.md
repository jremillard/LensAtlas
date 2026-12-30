# Telephoto lens with a diffractive surface, 8 elements, 585.002 mm, f/4.12

- lens: US6268969B1/example-5
- source: US6268969B1
- example: Example 5, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585.002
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.5 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 185.594 | 25 | 1.50451 / 68.5 | element 2 |
| 4 | -574.943 | 4.41 | air |  |
| 5 | 227.587 | 15.9 | 1.48700 / 70.4 | element 3 |
| 6 | 1634.485 | 11.16 | air |  |
| 7 | -539.171 | 7 | 1.78460 / 39.8 | element 4 |
| 8 | 285.254 | 121.49 | air |  |
| 9 | 104.508 | 10.8 | 1.48739 / 70.4 | element 5 |
| 10 | 459.797 | 0.62 | air |  |
| 11 | 70.658 | 5 | 1.60934 / 42.0 | element 6 |
| 12 | 57.996 | 33.98 | air |  |
| 13 | 249.265 | 6 | 1.82293 / 23.7 | element 7 |
| 14 | -1054.298 | 2.8 | 1.81745 / 46.1 | element 8 |
| 15 | 104.889 | 53.09 | air |  |
| 16 | infinity | 27.76 | air | stop |
| 17 | infinity | 2 | 1.51633 / 64.2 | filter or cover plate |
| 18 | infinity | 134.4543 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -1.817E-05 | 1.0117E-10 | -1.6581E-14 | 5.2668E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585.002 | mm | 2.34 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints C1 = +1.8170E-5 for the grooves. The minus sign is lost: with it the focal
  length is as printed (585 mm instead of 631 mm), the light is sharp over the whole field, and the
  power of the grooves is positive as the patent demands.
- With the diffractive surface (C2 = -1.8170E-05) the calculated focal length is 584.92 mm; without
  it the lens would be much longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
