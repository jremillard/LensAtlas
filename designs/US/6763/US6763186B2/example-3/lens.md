# Zoom lens, 17 elements, 7.5 to 72.5 mm, f/2.88 to 3.25

- lens: US6763186B2/example-3
- source: US6763186B2
- example: Third Numerical Example in text.md
- type: zoom lens
- elements: 17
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
lens". It has 17 elements and 2 aspheric surfaces. The focal length is 7.5 to 72.5 mm at f/2.88 to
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.88 | 30.95 | 1 | 34.91 | 2.87 | 13.07 | 3 | 7.901851 |
| 2 | 38.84 | not given | not given | 26.82 | 9.08 | 10.74 | 3 | 5.21 | 7.897356 |
| 3 | 72.5 | 3.25 | 3.55 | 34.11 | 1.8 | 7.33 | 8.08 | 3.53 | 7.892457 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.28 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 45.648 | 6.2 | 1.583126 / 59.4 | element 2, diffractive |
| 3 | -317.41 | 0.2 | air |  |
| 4 | 34.873 | 3.7 | 1.696797 / 55.5 | element 3 |
| 5 | 76.562 | d5 | air |  |
| 6 | 53.41 | 1 | 1.834807 / 42.7 | element 4 |
| 7 | 9.463 | 5.8 | air |  |
| 8 | -27.953 | 0.85 | 1.696797 / 55.5 | element 5 |
| 9 | 510.646 | 0.55 | air |  |
| 10 | 17.287 | 3.6 | 1.84666 / 23.8 | element 6 |
| 11 | -180.045 | 0.75 | 1.834807 / 42.7 | element 7 |
| 12 | 25.958 | d12 | air |  |
| 13 | infinity | 2.3 | air | stop |
| 14 | 61.886 | 2.2 | 1.696797 / 55.5 | element 8 |
| 15 | -41.592 | 0.8 | air |  |
| 16 | 55.431 | 2.9 | 1.603112 / 60.6 | element 9 |
| 17 | -15.897 | 0.6 | 1.84666 / 23.8 | element 10 |
| 18 | -38.085 | d18 | air |  |
| 19 | -21.615 | 2.1 | 1.688931 / 31.1 | element 11, asphere |
| 20 | -11.904 | 0.7 | 1.51633 / 64.1 | element 12 |
| 21 | 64.225 | d21 | air |  |
| 22 | 25.796 | 3 | 1.693501 / 53.2 | element 13 |
| 23 | -38.943 | 0.2 | air |  |
| 24 | 18.486 | 3.2 | 1.48749 / 70.2 | element 14 |
| 25 | -34.275 | 0.7 | 1.761821 / 26.5 | element 15 |
| 26 | 21.453 | 0.8 | air |  |
| 27 | -214.664 | 1.8 | 1.583126 / 59.4 | element 16 |
| 28 | -47.408 | d28 | air | asphere |
| 29 | infinity | 3.06 | 1.51633 / 64.2 | element 17 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.827969 | -1.44386E-05 | 6.87116E-09 | -1.44776E-09 |
| 28 | -14.7336 | 3.72234E-05 | 1.90091E-07 | -2.56973E-09 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -6.95842E-05 | 1.04394E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Third Numerical Example in text.md |
| f_2 | focal length | position 2 | 38.84 | mm | 0.155 | printed | Third Numerical Example in text.md |
| f_3 | focal length | position 3 | 72.5 | mm | 0.29 | printed | Third Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- In the text the refractive indices have slipped upward, one to each row. They were put back in
  order to the spaces that must be glass; then all printed focal lengths follow within 0.1 % and the
  image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
