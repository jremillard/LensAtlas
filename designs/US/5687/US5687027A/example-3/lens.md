# Zoom lens, 7 elements, 39.2 to 111.5 mm, f/3.6 to 10.24

- lens: US5687027A/example-3
- source: US5687027A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 111.5
- f_number: 3.6 to 10.24
- half_field_deg: 28.9 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for optical apparatus such as
camera". It has 7 elements and 2 aspheric surfaces. The focal length is 39.2 to 111.5 mm at f/3.6 to
10.24, with a half field of 28.9 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 39.2 | 3.6 | 28.9 | 11.69 | 11.67221 |
| 2 | 50.33 | not given | not given | 8.33 | 21.56318 |
| 3 | 111.5 | 10.24 | 11 | 1.85 | 75.89643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.45 | 1.8 | 1.64768 / 33.8 | element 1 |
| 2 | 63.65 | 1.09 | air |  |
| 3 | -23.68 | 1.5 | 1.84665 / 23.8 | element 2 |
| 4 | -55.69 | 3.98 | air | asphere |
| 5 | -104.45 | 2 | 1.48749 / 70.2 | element 3 |
| 6 | -22.27 | 0.1 | air |  |
| 7 | -97.7 | 3 | 1.48749 / 70.2 | element 4 |
| 8 | -15.01 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -44.13 | 0.05 | 1.52421 / 51.4 | element 5, asphere |
| 11 | -110 | 2.83 | 1.68893 / 31.1 | element 6 |
| 12 | -24.34 | 3.75 | air |  |
| 13 | -10.73 | 1.3 | 1.804 / 46.6 | element 7 |
| 14 | -61.58 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.777E-05 | 3.386E-07 | 2.875E-09 | 0 |
| 10 | 0 | 7.221E-05 | 3.289E-07 | 1.267E-09 | 1.935E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50.33 | mm | 0.201 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 111.5 | mm | 0.446 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens between surfaces 11 and 12 is 1.68893, the patent text
  has 1.68093. The Abbe number 31.1 belongs to 1.68893, as printed in example 2, and with it all
  three printed focal lengths follow.
- The text prints the first F-number as 36.0; taken as 3.60.
- The table was read by an AI from the text of the patent and traced before it was taken.
