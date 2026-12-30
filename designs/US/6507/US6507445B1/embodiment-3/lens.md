# Document scanner lens, 6 elements, 81.23 mm, f/5

- lens: US6507445B1/embodiment-3
- source: US6507445B1
- example: Numerical Value Embodiment 3 in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 81.23
- f_number: 5
- magnification: -0.22028
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanner lens by Canon Kabushiki Kaisha from the patent "Optical system and original
reading apparatus". It has 6 elements with spherical surfaces and one diffractive surface. The focal length is 81.23 mm at
f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 428.037 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the
  object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.493 | 4.71 | 1.60311 / 60.6 | element 1 |
| 2 | 45.652 | 1.6 | air |  |
| 3 | 18.458 | 2.86 | 1.74077 / 27.8 | element 2 |
| 4 | 13.682 | 6.07 | air |  |
| 5 | infinity | 1 | 1.51633 / 64.1 | plate of the diffractive element, element 3 |
| 6 | infinity | 1 | 1.51633 / 64.1 | diffractive surface inside the plate, element 4 |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 8.85 | air | stop |
| 9 | -13.524 | 4.88 | 1.74077 / 27.8 | element 5 |
| 10 | -20.086 | 1.21 | air |  |
| 11 | -71.619 | 4.48 | 1.60311 / 60.6 | element 6 |
| 12 | -25.428 | 76.3856 | air | to the image |

Materials are index / Abbe number.
| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -0.000252059 | -6.84531e-07 | -7.56156e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.23 | mm | 0.24 | printed | Numerical Value Embodiment 3 in text.md |
| magnification | magnification |  | -0.22028 |  | 0.001 | printed | Numerical Value Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Reading lens for a document scanner or copier. The patent prints no object distance: 428 mm is
  calculated from the printed magnification -0.22028.
- The coefficients of the diffractive surface are those of the phase divided by 2 pi / wavelength,
  as in the formula of the patent.
- Without the diffractive surface the focal length would be 82.98 mm, with it 81.21 mm (printed
  81.23).
- The table was read by an AI from the text of the patent and traced before it was taken.
