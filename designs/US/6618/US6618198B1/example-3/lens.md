# Zoom lens for reflex cameras, 10 elements, 29.65 to 74.83 mm, f/3.5 to 4.5

- lens: US6618198B1/example-3
- source: US6618198B1
- example: Numerical example 3, in text.md
- type: zoom lens for reflex cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.65 to 74.83
- f_number: 3.5 to 4.5
- half_field_deg: 36.1 to 16.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reflex cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and optical apparatus having image stabilizing function". It has 10 elements and 1
aspheric surface. The focal length is 29.65 to 74.83 mm at f/3.5 to 4.5, with a half field of 36.1
to 16.1 degrees. The table gives 3 positions.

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
| 1 | 29.65 | 3.5 | 36.1 | 37.09 | 2.34 | 18.45 | 0 | 44.13435 |
| 2 | 51.68 | not given | not given | 11.08 | 10.72 | 10.07 | 8.37 | 44.12773 |
| 3 | 74.83 | 4.5 | 16.1 | 0.91 | 19.09 | 1.7 | 16.75 | 44.12721 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.321 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 23.928 | 6.9 | air |  |
| 3 | -281.686 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 46.196 | 0.1 | air |  |
| 5 | 33.427 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 83.983 | d6 | air |  |
| 7 | 58.116 | 1.45 | 1.84666 / 23.8 | element 4 |
| 8 | 26.317 | 0.12 | air |  |
| 9 | 27.522 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -134.358 | 0.1 | air |  |
| 11 | 36.762 | 3.15 | 1.6968 / 55.5 | element 6 |
| 12 | -228.351 | d12 | air |  |
| 13 | infinity | 1.75 | air | stop |
| 14 | -47.294 | 2.1 | 1.85026 / 32.3 | element 7 |
| 15 | -23.767 | 1.3 | 1.60311 / 60.6 | element 8 |
| 16 | 50.584 | d16 | air |  |
| 17 | 168.851 | 1 | 1.71736 / 29.5 | element 9 |
| 18 | 29.281 | 0.4 | air |  |
| 19 | 32.347 | 6 | 1.60311 / 60.6 | element 10 |
| 20 | -39.707 | d20 | air | asphere |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 5.259191E-06 | -8.361761E-09 | 1.1271E-10 | -3.658179E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.65 | mm | 0.119 | printed | Numerical example 3, in text.md |
| f_2 | focal length | position 2 | 51.68 | mm | 0.207 | printed | Numerical example 3, in text.md |
| f_3 | focal length | position 3 | 74.83 | mm | 0.299 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the label d3 for the space behind surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
