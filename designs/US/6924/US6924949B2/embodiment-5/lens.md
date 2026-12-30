# Camera lens, 9 elements, 50.9986 mm, f/2.54

- lens: US6924949B2/embodiment-5
- source: US6924949B2
- example: Fifth Numerical Embodiment in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.9986
- f_number: 2.54
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 9 elements with spherical surfaces only. The focal length is 50.9986 mm at f/2.54,
with a half field of 23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.795 | 2.46 | 1.83481 / 42.7 | element 1 |
| 2 | -729.779 | 0.1 | air |  |
| 3 | 25.603 | 2.48 | 1.834 / 37.2 | element 2 |
| 4 | 42.873 | 0.54 | air |  |
| 5 | 91.192 | 1.6 | 1.58144 / 40.8 | element 3 |
| 6 | 19.075 | 4.01 | air |  |
| 7 | infinity | 5.35 | air | stop |
| 8 | -32.043 | 4.02 | 1.84666 / 23.8 | element 4, diffractive |
| 9 | -28.091 | 1.83 | air |  |
| 10 | -16.673 | 1.99 | 1.76182 / 26.5 | element 5 |
| 11 | -229.644 | 5.21 | 1.83481 / 42.7 | element 6 |
| 12 | -25.272 | 0.1 | air |  |
| 13 | -88.671 | 4.04 | 1.7725 / 49.6 | element 7 |
| 14 | -32.149 | 0.1 | air |  |
| 15 | 62.857 | 1.6 | 1.66672 / 48.3 | element 8 |
| 16 | 41.955 | 1.78 | air |  |
| 17 | 102.154 | 2.81 | 1.58144 / 40.8 | element 9 |
| 18 | -3539.971 | 43.49348 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -5.3662E-04 | 1.8219E-06 | -1.169E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.9986 | mm | 0.204 | printed | Fifth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- Two wrong signs corrected: r15 and r16 are printed as -62.857 and -41.955. With them the focal
  length is 35.3 instead of 50.9986; no single change repairs it, and with both signs turned the
  printed focal lengths of all three focusing positions follow within 0.02 %.
- Diffractive surface: the mark stands between several lines of the table. Surface 8 is the one that
  gives the printed focal length to 0.007 %; its neighbours do so less well.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 51.99: d14 = 27.33 (calculated focal length 51.9912); focal
  length 51.25: d14 = 7 (calculated focal length 51.2439).
- The table was read by an AI from the text of the patent and traced before it was taken.
