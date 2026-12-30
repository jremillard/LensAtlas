# Camera lens, 12 elements, 102.0081 mm, f/2.92

- lens: US6924949B2/embodiment-7
- source: US6924949B2
- example: Seventh Numerical Embodiment in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.0081
- f_number: 2.92
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 12 elements with spherical surfaces only. The focal length is 102.0081 mm at f/2.92,
with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.531 | 6.66 | 1.62299 / 58.2 | element 1, diffractive |
| 2 | -219.065 | 1.69 | air |  |
| 3 | 53.554 | 9 | 1.48749 / 70.2 | element 2 |
| 4 | -77.18 | 1.85 | 1.76182 / 26.5 | element 3 |
| 5 | 334.737 | 0.15 | air |  |
| 6 | 62.354 | 3 | 1.48749 / 70.2 | element 4 |
| 7 | 120.85 | 3.41 | air |  |
| 8 | 437.638 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | 26.341 | 4 | air |  |
| 10 | -92.098 | 1.4 | 1.51742 / 52.4 | element 6 |
| 11 | 29.186 | 3.84 | 1.84666 / 23.8 | element 7 |
| 12 | 226.004 | 20.47 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | infinity | 20 | air |  |
| 15 | 731.988 | 4.16 | 1.48749 / 70.2 | element 8 |
| 16 | -42.824 | 8.29 | air |  |
| 17 | 56.648 | 8.36 | 1.7725 / 49.6 | element 9 |
| 18 | -33.585 | 1.6 | 1.76182 / 26.5 | element 10 |
| 19 | 394.039 | 7.87 | air |  |
| 20 | -75.442 | 7.55 | 1.84666 / 23.8 | element 11 |
| 21 | -25.037 | 1.6 | 1.834 / 37.2 | element 12 |
| 22 | 196.576 | 41.3435 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -9.1882E-05 | 1.1917E-07 | -5.6489E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.0081 | mm | 0.408 | printed | Seventh Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- The table has a line without a number behind the stop (d13 is printed twice, 2.00 and
  "changeable"). It is entered as an air surface; the numbers of the later surfaces are one higher
  than in the patent, as in its table of distances.
- Wrong sign corrected: the radius 56.648 (r16 of the patent, surface 17 here) is printed with a
  minus sign. Without it the printed focal lengths of all three focusing positions follow within
  0.15 %; with it the lens has no positive focal length.
- Diffractive surface: the mark stands between several lines of the table. Surface 1 is the one that
  gives the printed focal length.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 81.42: d7 = 11.85, d12 = 12.03, d14 = 9.86, d19 = 17.26
  (calculated focal length 81.4722); focal length 59.36: d7 = 21.73, d12 = 2.15, d14 = 3, d19 =
  25.22 (calculated focal length 59.3773).
- The table was read by an AI from the text of the patent and traced before it was taken.
