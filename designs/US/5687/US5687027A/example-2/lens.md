# Zoom lens, 7 elements, 39.2 to 101.5 mm, f/3.91 to 10.13

- lens: US5687027A/example-2
- source: US5687027A
- example: Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 101.5
- f_number: 3.91 to 10.13
- half_field_deg: 28.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for optical apparatus such as
camera". It has 7 elements and 2 aspheric surfaces. The focal length is 39.2 to 101.5 mm at f/3.91
to 10.13, with a half field of 28.9 to 12.05 degrees. The table gives 3 positions.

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
| 1 | 39.2 | 3.91 | 28.9 | 10.82 | 12.77033 |
| 2 | 48.61 | not given | not given | 7.97 | 21.36405 |
| 3 | 101.5 | 10.13 | 12.05 | 1.78 | 69.77404 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.54 | 1.8 | 1.68893 / 31.1 | element 1 |
| 2 | 34.05 | 1.29 | air |  |
| 3 | -17.71 | 1.5 | 1.80518 / 25.4 | element 2 |
| 4 | -41.75 | 2.71 | air | asphere |
| 5 | -690 | 2 | 1.48749 / 70.2 | element 3 |
| 6 | -20.85 | 0.5 | air |  |
| 7 | -100.67 | 2.5 | 1.48749 / 70.2 | element 4 |
| 8 | -14.36 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -43.8 | 0.05 | 1.52421 / 51.4 | element 5, asphere |
| 11 | -110 | 2.83 | 1.69894 / 30.1 | element 6 |
| 12 | -23.92 | 3.75 | air |  |
| 13 | -10.59 | 1.3 | 1.804 / 46.6 | element 7 |
| 14 | -61.58 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.836E-05 | 5.162E-07 | 1.651E-09 | 0 |
| 10 | 0 | 7.32E-05 | 3.84E-07 | 2.948E-10 | 2.505E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 48.61 | mm | 0.194 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind the stop is 10.82 at the first position, the patent text has
  11.82. With it the printed focal length of 39.20 mm follows, as the other two do.
- The table was read by an AI from the text of the patent and traced before it was taken.
