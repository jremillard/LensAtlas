# Zoom lens, 4 elements, 36.2 to 82.3 mm, f/4.6 to 8.2

- lens: US5274504A/example-2
- source: US5274504A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 82.3
- f_number: 4.6 to 8.2
- half_field_deg: 30.85 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 4 elements and 3 aspheric
surfaces. The focal length is 36.2 to 82.3 mm at f/4.6 to 8.2, with a half field of 30.85 to 14.75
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

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.6 | 30.85 | 9.84 | 15.42 | 7.373713 |
| 2 | 55.71 | not given | not given | 9.65 | 7.62 | 26.57148 |
| 3 | 82.3 | 8.2 | 14.75 | 9.08 | 3.01 | 52.32923 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.84 | 1.5 | 1.84666 / 23.9 | element 1, asphere |
| 2 | 14.51 | d2 | air |  |
| 3 | 163.28 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -13 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | -33.29 | 2.5 | 1.59551 / 39.2 | element 3 |
| 7 | -21.34 | 5.48 | air | asphere |
| 8 | -15.74 | 1.7 | 1.7725 / 49.6 | element 4 |
| 9 | -551.1 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.18E-05 | -2.51E-07 | -5.24E-09 | 0 |
| 4 | 0 | 2.2E-05 | -9.52E-08 | 0 | 0 |
| 7 | 0 | -2.2E-05 | 2.96E-07 | -4.74E-09 | 2.3E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 55.71 | mm | 0.223 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 82.3 | mm | 0.329 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
