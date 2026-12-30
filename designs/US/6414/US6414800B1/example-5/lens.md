# Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.88

- lens: US6414800B1/example-5
- source: US6414800B1
- example: Numerical example 5, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.81
- f_number: 2.85 to 2.88
- half_field_deg: 29.95 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 2 aspheric surfaces. The focal
length is 1 to 7.81 mm at f/2.85 to 2.88, with a half field of 29.95 to 4.2 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 29.95 | 0.16 | 3.18 | 1.16 | 1.088413 |
| 2 | 4.23 | not given | not given | 2.43 | 0.91 | 0.47 | 1.784445 |
| 3 | 7.81 | 2.88 | 4.2 | 3.07 | 0.28 | 0.82 | 1.430607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.642 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 3.912 | 1.07 | 1.48749 / 70.2 | element 2 |
| 3 | -64.78 | 0.03 | air |  |
| 4 | 3.609 | 0.62 | 1.696797 / 55.5 | element 3 |
| 5 | 11.991 | d5 | air |  |
| 6 | 7.995 | 0.14 | 1.804 / 46.6 | element 4 |
| 7 | 0.969 | 0.56 | air |  |
| 8 | -3.157 | 0.12 | 1.719995 / 50.2 | element 5 |
| 9 | 5.381 | 0.09 | air |  |
| 10 | 2.037 | 0.37 | 1.84666 / 23.8 | element 6 |
| 11 | -16.452 | 0.11 | 1.772499 / 49.6 | element 7 |
| 12 | 4.155 | d12 | air |  |
| 13 | infinity | 0.26 | air | stop |
| 14 | 2.779 | 0.34 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 22.034 | 0.17 | air |  |
| 16 | 4.793 | 0.12 | 1.84666 / 23.8 | element 9 |
| 17 | 3.121 | 0.09 | air |  |
| 18 | 7.723 | 0.26 | 1.48749 / 70.2 | element 10 |
| 19 | -4.374 | 0.25 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -3.966 | 0.26 | 1.583126 / 59.4 | element 11 |
| 22 | -2.298 | 0.03 | air | asphere |
| 23 | 2.639 | 0.43 | 1.48749 / 70.2 | element 12 |
| 24 | -2.266 | 0.1 | 1.84666 / 23.8 | element 13 |
| 25 | -6.644 | 0.81 | air |  |
| 26 | infinity | 0.69 | 1.51633 / 64.1 | glass block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -6.07678 | 2.00357E-02 | -8.48873E-03 | -8.08599E-03 | 2.1796E-02 |
| 22 | -1.44735 | -1.34928E-02 | -7.81104E-04 | -2.2569E-03 | 1.088E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0085 | printed | Numerical example 5, in text.md |
| f_2 | focal length | position 2 | 4.23 | mm | 0.0085 | printed | Numerical example 5, in text.md |
| f_3 | focal length | position 3 | 7.81 | mm | 0.0085 | printed | Numerical example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- The table marks surface 22 as the aspheric one, the list of aspheric terms names surface 25. With
  the terms on surface 22 the image is sharp, on surface 25 it is not. The file follows the mark in
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
