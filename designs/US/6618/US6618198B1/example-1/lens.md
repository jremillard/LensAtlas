# Zoom lens for reflex cameras, 10 elements, 29.62 to 81.49 mm, f/4.1 to 5.9

- lens: US6618198B1/example-1
- source: US6618198B1
- example: Numerical example 1, in text.md
- type: zoom lens for reflex cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.62 to 81.49
- f_number: 4.1 to 5.9
- half_field_deg: 36.15 to 14.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reflex cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and optical apparatus having image stabilizing function". It has 10 elements and 1
aspheric surface. The focal length is 29.62 to 81.49 mm at f/4.1 to 5.9, with a half field of 36.15
to 14.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.62 | 4.1 | 36.15 | 34.28 | 2.14 | 8.62 | 0 | 43.1289 |
| 2 | 54.22 | not given | not given | 10.47 | 5.93 | 4.83 | 14.49 | 43.13121 |
| 3 | 81.49 | 5.9 | 14.85 | 1.13 | 9.72 | 1.04 | 28.98 | 43.13339 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.437 | 1.8 | 1.6968 / 55.5 | element 1 |
| 2 | 21.458 | 6.56 | air |  |
| 3 | 229.741 | 1.5 | 1.72916 / 54.7 | element 2 |
| 4 | 30.449 | 1.9 | air |  |
| 5 | 25.886 | 2.73 | 1.84666 / 23.8 | element 3 |
| 6 | 37.968 | d6 | air |  |
| 7 | 24.231 | 1.3 | 1.80518 / 25.4 | element 4 |
| 8 | 14.955 | 5 | 1.55963 / 61.2 | element 5 |
| 9 | -88.239 | 0.15 | air |  |
| 10 | 31.026 | 2 | 1.6968 / 55.5 | element 6 |
| 11 | 224.789 | d11 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | -33.283 | 1.7 | 1.84666 / 23.8 | element 7 |
| 14 | -16.122 | 1.1 | 1.60562 / 43.7 | element 8 |
| 15 | 39.023 | d15 | air |  |
| 16 | 77.037 | 1.3 | 1.84666 / 23.8 | element 9 |
| 17 | 30.801 | 1.6 | air |  |
| 18 | 35.956 | 4 | 1.51633 / 64.1 | element 10 |
| 19 | -39.173 | d19 | air | asphere |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 1.416455E-05 | 2.139864E-09 | 9.652477E-10 | -5.607167E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.62 | mm | 0.118 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 54.22 | mm | 0.217 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 81.49 | mm | 0.326 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
