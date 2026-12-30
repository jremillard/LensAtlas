# Zoom lens, 15 elements, 28.52 to 101.5 mm, f/3.5 to 4.67

- lens: US5978153A/example-4
- source: US5978153A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.52 to 101.5
- f_number: 3.5 to 4.67
- half_field_deg: 37.2 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with diffractive optical elements".
It has 15 elements and diffractive surfaces. The focal length is 28.52 to 101.5 mm at f/3.5 to
4.67, with a half field of 37.2 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the d
  line (587.6 nm), first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is
  φ λ / 587.6 nm. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus,
  with the diffractive surfaces.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.52 | 3.5 | 37.2 | 1.22 | 15.51 | 3.23 | 6.68 | 39.692 |
| 2 | 53.8 | not given | not given | 15.85 | 8.16 | 6.23 | 3.56 | 46.15 |
| 3 | 101.5 | 4.67 | 12.05 | 29.1 | 2.1 | 7.74 | 1.61 | 52.641 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.671 | 2 | 1.846659 / 23.8 | element 1 |
| 2 | 53.149 | 5.67 | 1.696797 / 55.5 | element 2 |
| 3 | 263.494 | 0.12 | air | diffractive |
| 4 | 45.795 | 4.81 | 1.712995 / 53.8 | element 3 |
| 5 | 126.7 | d5 | air |  |
| 6 | 59.612 | 1.2 | 1.834 / 37.2 | element 4, diffractive |
| 7 | 13.322 | 6.14 | air |  |
| 8 | -72.6 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 35.106 | 0.1 | air |  |
| 10 | 22.86 | 4.4 | 1.846658 / 23.9 | element 6 |
| 11 | -53.615 | 0.6 | air |  |
| 12 | -30.389 | 1.1 | 1.834807 / 42.7 | element 7 |
| 13 | 259.025 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 25.86 | 1.2 | 1.846659 / 23.8 | element 8 |
| 16 | 14.543 | 5.83 | 1.603112 / 60.7 | element 9 |
| 17 | -39.747 | 0.12 | air |  |
| 18 | 29.605 | 2.1 | 1.772499 / 49.6 | element 10 |
| 19 | 70.836 | d19 | air |  |
| 20 | -44.026 | 3.35 | 1.755199 / 27.5 | element 11 |
| 21 | -13.22 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | 82.687 | d22 | air |  |
| 23 | 244.005 | 5.45 | 1.48749 / 70.2 | element 13 |
| 24 | -17.781 | 0.12 | air |  |
| 25 | 68.402 | 2.58 | 1.696797 / 5.55 | element 14 |
| 26 | -93.016 | 3 | air |  |
| 27 | -19.199 | 1.4 | 1.846659 / 23.8 | element 15 |
| 28 | -55.904 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -5.42089E-05 | 2.31418E-08 | -5.53092E-11 | 4.4348E-14 |
| 6 | 0.000141208 | -1.52038E-07 | 4.36482E-09 | -1.29261E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.52 | mm | 0.15 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 53.8 | mm | 0.215 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only together with the diffractive surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
