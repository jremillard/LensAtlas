# Camera lens, 10 elements, 99.27126 mm, f/2.89

- lens: US6924949B2/embodiment-4
- source: US6924949B2
- example: Fourth Numerical Embodiment in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.27126
- f_number: 2.89
- half_field_deg: 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 10 elements with spherical surfaces only. The focal length is 99.27126 mm at f/2.89,
with a half field of 12.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.7 | 4.2 | 1.713 / 53.9 | element 1 |
| 2 | 167.876 | 0.1 | air |  |
| 3 | 60.406 | 4.2 | 1.83481 / 42.7 | element 2 |
| 4 | 90.573 | 9.63 | air |  |
| 5 | 85.823 | 6.31 | 1.834 / 37.2 | element 3 |
| 6 | -4510.219 | 0.74 | air |  |
| 7 | -121.466 | 1.8 | 1.78472 / 25.7 | element 4 |
| 8 | 54.598 | 3.56 | air | diffractive |
| 9 | infinity | 3.54 | air | stop |
| 10 | -56.2 | 1.8 | 1.60342 / 38 | element 5 |
| 11 | -581.487 | 4.5 | 1.83481 / 42.7 | element 6 |
| 12 | -60.821 | 1.8 | air |  |
| 13 | 348.604 | 4 | 1.834 / 37.2 | element 7 |
| 14 | -114.818 | 1.34 | air |  |
| 15 | 50.78 | 4 | 1.83481 / 42.7 | element 8 |
| 16 | -239.199 | 0.1 | air |  |
| 17 | -248.58 | 3 | 1.7725 / 49.6 | element 9 |
| 18 | 30.282 | 14.72 | air |  |
| 19 | 31.589 | 4 | 1.48749 / 70.2 | element 10 |
| 20 | 35.273 | 45.39478 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -2.6408E-04 | 3.9171E-07 | -5.6015E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.27126 | mm | 0.397 | printed | Fourth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- Diffractive surface: the mark stands between several lines of the table. Surface 8 is the one that
  gives the printed focal length to 0.005 %; its neighbours do so less well.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 82.54: d14 = 34.44 (calculated focal length 82.5476); focal
  length 70.64: d14 = 67.54 (calculated focal length 70.6436).
- The table was read by an AI from the text of the patent and traced before it was taken.
