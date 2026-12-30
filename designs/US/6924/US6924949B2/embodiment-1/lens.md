# Camera lens, 6 elements, 34.73836 mm, f/2.9

- lens: US6924949B2/embodiment-1
- source: US6924949B2
- example: First Numerical Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.73836
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 6 elements with spherical surfaces only. The focal length is 34.73836 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.963 | 2.47 | 1.7725 / 49.6 | element 1, diffractive |
| 2 | 76.991 | 0.1 | air |  |
| 3 | 12.335 | 3.4 | 1.7495 / 35.3 | element 2 |
| 4 | -346.452 | 1.8 | 1.76182 / 26.5 | element 3 |
| 5 | 9.016 | 3.72 | air |  |
| 6 | infinity | 4.82 | air | stop |
| 7 | -9.41 | 1 | 1.7495 / 35.3 | element 4 |
| 8 | 608.44 | 2.16 | 1.60342 / 38 | element 5 |
| 9 | -12.43 | 0.1 | air |  |
| 10 | -389.588 | 1.58 | 1.83481 / 42.7 | element 6 |
| 11 | -26.84 | 15.81922 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -4.2979E-04 | 2.332E-06 | 2.6528E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.73836 | mm | 0.139 | printed | First Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- Diffractive surface: the mark stands between several lines of the table. Surface 1 is the one that
  gives the printed focal length to 0.000 %; its neighbours do so less well.
- The table was read by an AI from the text of the patent and traced before it was taken.
