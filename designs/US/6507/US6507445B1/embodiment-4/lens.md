# Document scanner lens, 7 elements, 84.01 mm, f/4.5

- lens: US6507445B1/embodiment-4
- source: US6507445B1
- example: Numerical Value Embodiment 4 in text.md
- type: document scanner lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.01
- f_number: 4.5
- magnification: -0.22028
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanner lens by Canon Kabushiki Kaisha from the patent "Optical system and original
reading apparatus". It has 7 elements with spherical surfaces and one diffractive surface. The focal length is 84.01 mm at
f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 434.506 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the
  object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.187 | 7.67 | 1.60311 / 60.6 | element 1 |
| 2 | 50.906 | 0.27 | air |  |
| 3 | 19.689 | 3.04 | 1.78472 / 25.7 | element 2 |
| 4 | 14.612 | 7.64 | air |  |
| 5 | infinity | 1 | 1.51633 / 64.1 | plate of the diffractive element, element 3 |
| 6 | infinity | 1 | 1.51633 / 64.1 | diffractive surface inside the plate, element 4 |
| 7 | infinity | 0.49 | air |  |
| 8 | infinity | 9.32 | air | stop |
| 9 | -14.924 | 2.08 | 1.61293 / 37 | element 5 |
| 10 | -28.784 | 4.74 | 1.62299 / 58.2 | element 6 |
| 11 | -21.404 | 1.95 | air |  |
| 12 | -97.015 | 5.39 | 1.60311 / 60.6 | element 7 |
| 13 | -31.734 | 77.3974 | air | to the image |

Materials are index / Abbe number.
| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -0.00023565 | -2.12342e-07 | -3.10424e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.01 | mm | 0.25 | printed | Numerical Value Embodiment 4 in text.md |
| magnification | magnification |  | -0.22028 |  | 0.001 | printed | Numerical Value Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Reading lens for a document scanner or copier. The patent prints no object distance: 434.5 mm is
  calculated from the printed magnification -0.22028.
- The coefficients of the diffractive surface are those of the phase divided by 2 pi / wavelength,
  as in the formula of the patent.
- Without the diffractive surface the focal length would be 85.59 mm, with it 84.00 mm (printed
  84.01).
- The table was read by an AI from the text of the patent and traced before it was taken.
