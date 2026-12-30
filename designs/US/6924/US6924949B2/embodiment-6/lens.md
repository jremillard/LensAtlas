# Camera lens, 10 elements, 97.17317 mm, f/2.92

- lens: US6924949B2/embodiment-6
- source: US6924949B2
- example: Sixth Numerical Embodiment in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 97.17317
- f_number: 2.92
- half_field_deg: 12.55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and optical device having the
same". It has 10 elements with spherical surfaces only. The focal length is 97.17317 mm at f/2.92,
with a half field of 12.55 degrees.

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
- Half field: 12.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.364 | 5.58 | 1.7725 / 49.6 | element 1, diffractive |
| 2 | -874.343 | 0.15 | air |  |
| 3 | 45.893 | 11.14 | 1.60311 / 60.6 | element 2 |
| 4 | -78.345 | 1.85 | 1.69895 / 30.1 | element 3 |
| 5 | 39.713 | 1.23 | air |  |
| 6 | 53.194 | 4.46 | 1.883 / 40.8 | element 4 |
| 7 | 3001.149 | 1.35 | air |  |
| 8 | -9270.72 | 1.4 | 1.60311 / 60.6 | element 5 |
| 9 | 19.633 | 5.95 | air |  |
| 10 | -103.71 | 1.4 | 1.48749 / 70.2 | element 6 |
| 11 | 21.843 | 4.28 | 1.834 / 37.2 | element 7 |
| 12 | 95.936 | 23.31 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | infinity | 20.95 | air |  |
| 15 | infinity | 3.89 | 1.48749 / 70.2 | element 8 |
| 16 | -45.107 | 7.93 | air |  |
| 17 | 67.66 | 6.9 | 1.48749 / 70.2 | element 9 |
| 18 | -48.739 | 1.6 | 1.69895 / 30.1 | element 10 |
| 19 | -644.867 | 54.5504 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -1.8029E-04 | 1.8025E-07 | -6.38077E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 97.17317 | mm | 0.389 | printed | Sixth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, C3 of the patent belong to h², h⁴, h⁶ and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal length follows.
- The table has a line without a number behind the stop (d13 is printed twice, 2.00 and
  "changeable"). It is entered as an air surface; the numbers of the later surfaces are one higher
  than in the patent, as in its table of distances.
- The indices of the fourth and fifth lens stand one line too low (n4 = 1.88300 at the air space d7,
  n5 = 1.60311). With 1.88300 for the fourth lens (d6) and 1.60311 for the fifth (d8) the printed
  focal lengths of all four focusing positions follow within 0.03 %; as printed they do not.
- Diffractive surface: the mark stands between several lines of the table. Surface 1 is the one that
  gives the printed focal length.
- The lens is entered for a distant object. For near objects the patent prints these spaces, without
  the object distances: focal length 100.25: d7 = 11.39, d12 = 13.27, d14 = 8.82 (calculated focal
  length 100.2627); focal length 81.21: d7 = 22.39, d12 = 2.27, d14 = 3.95 (calculated focal length
  81.2338); focal length 100.6: d7 = 3.35, d12 = 21.31, d14 = 18.52 (calculated focal length
  100.6143).
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 57.94903 here. The narrow beam on the axis meets at 54.5504;
  two separate calculations agree on this.
