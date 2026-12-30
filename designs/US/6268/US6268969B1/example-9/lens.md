# Telephoto lens with a diffractive surface, 9 elements, 292.585 mm, f/2.91

- lens: US6268969B1/example-9
- source: US6268969B1
- example: Example 9, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.585
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Canon. A ring pattern on the back of a flat plate in front bends the light
by diffraction and corrects the colors, so that no fluorite is needed. 9 elements, all surfaces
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 1 | air | diffractive |
| 3 | 118.867 | 16.2 | 1.51633 / 64.1 | element 2 |
| 4 | -658.466 | 0.15 | air |  |
| 5 | 117.413 | 14.5 | 1.51823 / 59.0 | element 3 |
| 6 | -501.987 | 1.57 | air |  |
| 7 | -401.282 | 4.5 | 1.87130 / 31.6 | element 4 |
| 8 | 270.797 | 37.59 | air |  |
| 9 | 58.23 | 5 | 1.53513 / 49.1 | element 5 |
| 10 | 47.229 | 14.66 | air |  |
| 11 | -337.61 | 4.5 | 1.85000 / 23.0 | element 6 |
| 12 | -119.558 | 3.2 | 1.55484 / 44.8 | element 7 |
| 13 | 83.468 | 29.68 | air |  |
| 14 | 1305.135 | 2.5 | 1.57147 / 41.1 | element 8 |
| 15 | 121.977 | 5.3 | 1.73544 / 52.1 | element 9 |
| 16 | -304.382 | 3 | air |  |
| 17 | infinity | 33.5 | air | stop |
| 18 | infinity | 2 | 1.51633 / 64.2 | filter or cover plate |
| 19 | infinity | 86.2285 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -3.74E-05 | 2.3674E-09 | -2.5645E-13 | 3.0641E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.585 | mm | 1.1703 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the diffractive surface (C2 = -3.7400E-05) the calculated focal length is 292.59 mm; without
  it the lens would be much longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
