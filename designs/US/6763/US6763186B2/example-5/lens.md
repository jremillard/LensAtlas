# Zoom lens, 12 elements, 7.42 to 28.1 mm, f/2.88 to 4.14

- lens: US6763186B2/example-5
- source: US6763186B2
- example: Fifth Numerical Example in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.42 to 28.1
- f_number: 2.88 to 4.14
- half_field_deg: 31.25 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and camera incorporating such zoom
lens". It has 12 elements and 3 aspheric surfaces. The focal length is 7.42 to 28.1 mm at f/2.88 to
4.14, with a half field of 31.25 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 7.42 | 2.88 | 31.25 | 1.1 | 29.72 | 4.96 | 1.500183 |
| 2 | 23.15 | not given | not given | 15.89 | 6.68 | 11.4 | 3.313753 |
| 3 | 28.1 | 4.14 | 9.1 | 17.08 | 2.81 | 12.99 | 4.399774 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.413 | 3.6 | 1.51633 / 64.1 | element 1 |
| 2 | 201.831 | d2 | air |  |
| 3 | -223.49 | 0.9 | 1.834807 / 42.7 | element 2 |
| 4 | 32 | 1.1 | 1.834807 / 42.7 | element 3, diffractive |
| 5 | 7.756 | 3.4 | air | asphere |
| 6 | 14.867 | 2.7 | 1.84666 / 23.9 | element 4 |
| 7 | 39.21 | d7 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 9.303 | 2.8 | 1.7433 / 49.3 | element 5, asphere |
| 10 | -115.903 | 0.3 | air |  |
| 11 | 10.208 | 2.4 | 1.696797 / 55.5 | element 6 |
| 12 | 44.886 | 0.7 | 1.84666 / 23.9 | element 7 |
| 13 | 5.465 | d13 | air |  |
| 14 | 20.056 | 2.8 | 1.73077 / 40.5 | element 8, asphere |
| 15 | -13.034 | 0.8 | 1.693501 / 53.2 | element 9 |
| 16 | -80.333 | 3 | air |  |
| 17 | infinity | 1.2 | 1.5168 / 64.2 | element 10 |
| 18 | infinity | 1.56 | 1.55232 / 63.4 | element 11 |
| 19 | infinity | 0.74 | 1.55671 / 58.6 | element 12 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.64927 | 5.116166E-04 | -5.32355E-06 | 5.40717E-08 | -2.74472E-10 |
| 9 | -1.73832 | 1.38186E-04 | -2.36879E-07 | -1.46375E-08 | 0 |
| 14 | -16.9689 | 2.25785E-04 | -2.87908E-06 | 2.06276E-08 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -4.831E-04 | 7.876E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.42 | mm | 0.0297 | printed | Fifth Numerical Example in text.md |
| f_2 | focal length | position 2 | 23.15 | mm | 0.0926 | printed | Fifth Numerical Example in text.md |
| f_3 | focal length | position 3 | 28.1 | mm | 0.112 | printed | Fifth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- In the text the refractive indices have slipped upward, one to each row. They were put back in
  order to the spaces that must be glass; then all printed focal lengths follow within 0.1 % and the
  image stays in place.
- Lost minus signs: r15 and r16 are printed as 13.034 and 80.333. With -13.034 and -80.333 (as in
  example 4) the printed focal lengths follow within 0.1 %; as printed they are 8.93, 29.4 and 36.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
