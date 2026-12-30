# Camera lens, 6 elements, 35.4998 mm, f/2.89

- lens: US6924949B2/embodiment-2
- source: US6924949B2
- example: Second Numerical Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.4998
- f_number: 2.89
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 6 elements with spherical surfaces only. The focal length is 35.4998 mm at f/2.89.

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
| 1 | 27.173 | 1.5 | 1.83481 / 42.7 | element 1, diffractive |
| 2 | 85.947 | 0.1 | air |  |
| 3 | 12.208 | 1.82 | 1.83481 / 42.7 | element 2 |
| 4 | 37.535 | 3.02 | 1.72825 / 28.5 | element 3 |
| 5 | 9.009 | 2.67 | air |  |
| 6 | infinity | 7.34 | air | stop |
| 7 | -9.457 | 0.95 | 1.70154 / 41.2 | element 4 |
| 8 | -110.551 | 2.48 | 1.48749 / 70.2 | element 5 |
| 9 | -11.716 | 0.1 | air |  |
| 10 | -190.444 | 2 | 1.83481 / 42.7 | element 6 |
| 11 | -22.871 | 17.744 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -4.449E-04 | 2.052E-06 | -2.8949E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.4998 | mm | 0.142 | printed | Second Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- Diffractive surface: the mark stands between several lines of the table. Surface 1 is the one that
  gives the printed focal length to 0.003 %; its neighbours do so less well.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 34.45: d6 = 5.17 (calculated focal length 34.4521); focal
  length 34.09: d6 = 4.4 (calculated focal length 34.0954).
- The table was read by an AI from the text of the patent and traced before it was taken.
