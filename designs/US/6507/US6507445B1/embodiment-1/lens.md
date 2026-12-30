# Document scanner lens, 6 elements, 83.92 mm, f/4.5

- lens: US6507445B1/embodiment-1
- source: US6507445B1
- example: Numerical Value Embodiment 1 in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 83.92
- f_number: 4.5
- magnification: -0.22028
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanner lens by Canon Kabushiki Kaisha from the patent "Optical system and original
reading apparatus". It has 6 elements with spherical surfaces and one diffractive surface. The focal length is 83.92 mm at
f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 439.814 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the
  object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.125 | 6.58 | 1.60311 / 60.6 | element 1 |
| 2 | 48.636 | 0.79 | air |  |
| 3 | 19.992 | 3.6 | 1.78472 / 25.7 | element 2 |
| 4 | 14.547 | 7.27 | air |  |
| 5 | infinity | 1 | 1.51633 / 64.1 | plate of the diffractive element, element 3 |
| 6 | infinity | 1 | 1.51633 / 64.1 | diffractive surface inside the plate, element 4 |
| 7 | infinity | 0.66 | air |  |
| 8 | infinity | 8.46 | air | stop |
| 9 | -13.496 | 3.6 | 1.78472 / 25.7 | element 5 |
| 10 | -18.427 | 0.52 | air |  |
| 11 | -60.843 | 5.78 | 1.60311 / 60.6 | element 6 |
| 12 | -23.651 | 79.6937 | air | to the image |

Materials are index / Abbe number.
| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -0.000235432 | 6.13749e-08 | -1.06636e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.92 | mm | 0.25 | printed | Numerical Value Embodiment 1 in text.md |
| magnification | magnification |  | -0.22028 |  | 0.001 | printed | Numerical Value Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Reading lens for a document scanner or copier. The patent prints no object distance: 439.8 mm is
  calculated from the printed magnification -0.22028.
- The coefficients of the diffractive surface are those of the phase divided by 2 pi / wavelength,
  as in the formula of the patent.
- Without the diffractive surface the focal length would be 85.61 mm, with it 83.90 mm (printed
  83.92).
- The table was read by an AI from the text of the patent and traced before it was taken.
