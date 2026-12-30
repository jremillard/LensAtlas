# Zoom lens for reflex cameras, 10 elements, 29.5 to 76.08 mm, f/3.5 to 4.5

- lens: US6618198B1/example-4
- source: US6618198B1
- example: Numerical example 4, in text.md
- type: zoom lens for reflex cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.5 to 76.08
- f_number: 3.5 to 4.5
- half_field_deg: 36.25 to 15.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reflex cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and optical apparatus having image stabilizing function". It has 10 elements and 1
aspheric surface. The focal length is 29.5 to 76.08 mm at f/3.5 to 4.5, with a half field of 36.25
to 15.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d20 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.5 | 3.5 | 36.25 | 37.7 | 2.34 | 15 | 0 | 42.91628 |
| 2 | 52.01 | not given | not given | 11.3 | 8.93 | 8.42 | 10.49 | 42.89432 |
| 3 | 76.08 | 4.5 | 15.85 | 0.86 | 15.51 | 1.84 | 20.98 | 42.88444 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.782 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 23.79 | 6.9 | air |  |
| 3 | -626.792 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 38.638 | 0.5 | air |  |
| 5 | 31.839 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 79.657 | d6 | air |  |
| 7 | 54.334 | 1.45 | 1.84666 / 23.8 | element 4 |
| 8 | 24.872 | 0.12 | air |  |
| 9 | 25.99 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -193.042 | 0.1 | air |  |
| 11 | 33.276 | 3.15 | 1.6968 / 56.5 | element 6 |
| 12 | -203.247 | d12 | air |  |
| 13 | infinity | 1.75 | air | stop |
| 14 | -45.434 | 2.1 | 1.85026 / 32.3 | element 7 |
| 15 | -22.412 | 1.3 | 1.60311 / 60.6 | element 8 |
| 16 | 51.298 | d16 | air |  |
| 17 | 151.346 | 1 | 1.71736 / 29.5 | element 9 |
| 18 | 26.62 | 0.4 | air |  |
| 19 | 29.218 | 6 | 1.58313 / 59.4 | element 10 |
| 20 | -42.587 | d20 | air | asphere |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 7.335475E-06 | -2.472863E-08 | 4.115772E-10 | -1.490244E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.5 | mm | 0.118 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 52.01 | mm | 0.208 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 76.08 | mm | 0.304 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
