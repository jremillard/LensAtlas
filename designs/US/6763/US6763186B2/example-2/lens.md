# Zoom lens, 16 elements, 7.5 to 72.5 mm, f/2.88 to 3.25

- lens: US6763186B2/example-2
- source: US6763186B2
- example: Second Numerical Example in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 72.5
- f_number: 2.88 to 3.25
- half_field_deg: 30.95 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and camera incorporating such zoom
lens". It has 16 elements and 2 aspheric surfaces. The focal length is 7.5 to 72.5 mm at f/2.88 to
3.25, with a half field of 30.95 to 3.55 degrees. The table gives 3 positions.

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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.88 | 30.95 | 1 | 32.53 | 2.87 | 12.12 | 7.430111 |
| 2 | 40.99 | not given | not given | 24.97 | 8.56 | 10.82 | 4.17 | 7.428649 |
| 3 | 72.5 | 3.25 | 3.55 | 31.73 | 1.8 | 3.61 | 11.38 | 7.424906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.894 | 1.7 | 1.84666 / 23.8 | element 1 |
| 2 | 44.352 | 5.7 | 1.603112 / 60.6 | element 2, diffractive |
| 3 | -264.922 | 0.2 | air |  |
| 4 | 35.61 | 3.7 | 1.696797 / 55.5 | element 3 |
| 5 | 95.547 | d5 | air |  |
| 6 | 111.4 | 1 | 1.834807 / 42.7 | element 4 |
| 7 | 9.673 | 4.8 | air |  |
| 8 | -28.868 | 0.85 | 1.712995 / 53.9 | element 5 |
| 9 | 131.179 | 0.55 | air |  |
| 10 | 18.009 | 3.6 | 1.84666 / 23.8 | element 6 |
| 11 | -112.832 | 0.75 | 1.804 / 46.6 | element 7 |
| 12 | 31.123 | d12 | air |  |
| 13 | infinity | 2.3 | air | stop |
| 14 | 62.11 | 2.2 | 1.696797 / 55.5 | element 8 |
| 15 | -34.2 | 0.8 | air |  |
| 16 | 27.918 | 2.9 | 1.603112 / 60.6 | element 9 |
| 17 | -18.879 | 0.6 | 1.84666 / 23.8 | element 10 |
| 18 | -75.714 | d18 | air |  |
| 19 | -21.892 | 2.1 | 1.688931 / 31.1 | element 11, asphere |
| 20 | -11.422 | 0.7 | 1.51633 / 64.1 | element 12 |
| 21 | 27.434 | d21 | air |  |
| 22 | 48.792 | 3 | 1.693501 / 53.2 | element 13 |
| 23 | -21.168 | 0.2 | air |  |
| 24 | 18.847 | 3.2 | 1.48749 / 70.2 | element 14 |
| 25 | -19.321 | 0.7 | 1.761821 / 26.5 | element 15 |
| 26 | 44.63 | 5 | air | asphere |
| 27 | infinity | 3.06 | 1.51633 / 64.2 | element 16 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 3.09577 | 2.72742E-05 | 2.04075E-07 | -5.21574E-09 |
| 26 | 0.127888 | 2.0078E-05 | 5.82644E-08 | 7.555E-10 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -7.49581E-05 | 2.41151E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Second Numerical Example in text.md |
| f_2 | focal length | position 2 | 40.99 | mm | 0.164 | printed | Second Numerical Example in text.md |
| f_3 | focal length | position 3 | 72.5 | mm | 0.29 | printed | Second Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- In the text the refractive indices have slipped upward, one to each row. They were put back in
  order to the spaces that must be glass; then all printed focal lengths follow within 0.1 % and the
  image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
