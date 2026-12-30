# Zoom lens, 4 elements, 36.1 to 101.51 mm, f/4.1 to 8.8

- lens: US5274504A/example-5
- source: US5274504A
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 101.51
- f_number: 4.1 to 8.8
- half_field_deg: 30.85 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 4 elements and 3 aspheric
surfaces. The focal length is 36.1 to 101.51 mm at f/4.1 to 8.8, with a half field of 30.85 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 4.1 | 30.85 | 9.61 | 17.57 | 3.88 | 7.05874 |
| 2 | 63.73 | not given | not given | 9.55 | 7.79 | 3.98 | 33.40744 |
| 3 | 101.51 | 8.8 | 12.05 | 9.03 | 2.81 | 4.17 | 69.10583 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.03 | 1.5 | 1.68893 / 31.1 | element 1, asphere |
| 2 | 15.51 | d2 | air |  |
| 3 | 149.21 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -13.04 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | -67.52 | 3.3 | 1.54814 / 45.8 | element 3 |
| 7 | -23 | d7 | air | asphere |
| 8 | -14.18 | 1.7 | 1.7725 / 49.6 | element 4 |
| 9 | 1945.58 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.51E-05 | -4.22E-07 | -3.92E-09 | -4.74E-12 |
| 4 | 0 | 1.95E-05 | -9.05E-09 | 0 | 0 |
| 7 | 0 | -3.43E-05 | 1.71E-08 | -4.62E-10 | -2.93E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 63.73 | mm | 0.255 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 101.51 | mm | 0.406 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
