# Camera lens, 14 elements, 180.0042 mm, f/3.6

- lens: US6924949B2/embodiment-8
- source: US6924949B2
- example: Eighth Numerical Embodiment in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180.0042
- f_number: 3.6
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 14 elements with spherical surfaces only. The focal length is 180.0042 mm at f/3.6,
with a half field of 6.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -250.911 | 3.55 | 1.51633 / 64.1 | element 1 |
| 2 | -111.51 | 0.15 | air |  |
| 3 | 101.658 | 8.97 | 1.48749 / 70.2 | element 2 |
| 4 | -93.826 | 1.89 | air |  |
| 5 | -86.687 | 2.7 | 1.834 / 37.2 | element 3 |
| 6 | -847.355 | 0.15 | air |  |
| 7 | 51.759 | 5.75 | 1.48749 / 70.2 | element 4 |
| 8 | 158.8 | 11.13 | air |  |
| 9 | 51.995 | 2.9 | 1.83481 / 42.7 | element 5, diffractive |
| 10 | 37.408 | 2.49 | air |  |
| 11 | 73.131 | 3.95 | 1.48749 / 70.2 | element 6 |
| 12 | -247.516 | 2.36 | air |  |
| 13 | -2186.697 | 1.8 | 1.83481 / 42.7 | element 7 |
| 14 | 47.336 | 4.1 | air |  |
| 15 | -95.398 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 52.429 | 4.22 | 1.84666 / 23.8 | element 9 |
| 17 | 358.965 | 35.5 | air |  |
| 18 | infinity | 12.3 | air | stop |
| 19 | 38.007 | 5.16 | 1.71999 / 50.2 | element 10 |
| 20 | 3906.039 | 0.15 | air |  |
| 21 | 85.129 | 4.7 | 1.51633 / 64.1 | element 11 |
| 22 | -52.785 | 3.22 | 1.58144 / 40.8 | element 12 |
| 23 | 26.62 | 25.3 | air |  |
| 24 | -24.417 | 3 | 1.84666 / 23.8 | element 13 |
| 25 | -27.162 | 0.15 | air |  |
| 26 | 60.116 | 4.38 | 1.48749 / 70.2 | element 14 |
| 27 | 200.876 | 70.70706 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | -7.709E-05 | 2.9651E-08 | -2.137E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180.00418 | mm | 0.72 | printed | Eighth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- Lost minus sign: r22 is printed as "=52.785". With -52.785 the printed focal lengths of all three
  focusing positions follow within 0.01 %.
- Diffractive surface: the mark stands between several lines of the table. Surface 9 is the one that
  gives the printed focal length.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 154.85: d12 = 19.23, d17 = 18.63, d18 = 6.33, d23 = 31.28
  (calculated focal length 154.8483); focal length 116.55: d12 = 35.71, d17 = 2.15, d18 = 0.5, d23 =
  37.11 (calculated focal length 116.5487).
- The table was read by an AI from the text of the patent and traced before it was taken.
