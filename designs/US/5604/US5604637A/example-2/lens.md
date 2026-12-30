# Zoom lens, 12 elements, 33.5 to 94.06 mm, f/4.21 to 7.14

- lens: US5604637A/example-2
- source: US5604637A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 33.5 to 94.06
- f_number: 4.21 to 7.14
- half_field_deg: 16.98 to 8.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 33.5 to 94.06 mm at f/4.21 to 7.14, with a half field of 16.98 to
8.97 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 33.5 | 4.21 | 16.98 | 84.91 | 7.55 | 47.42937 |
| 2 | 49.65 | not given | not given | 42.84 | 25.6 | 43.92085 |
| 3 | 63.98 | not given | not given | 23.37 | 43.13 | 39.13453 |
| 4 | 94.06 | 7.14 | 8.97 | 1.98 | 86.64 | 21.42893 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.6 | 1.48749 / 70.4 | element 1 |
| 2 | -231.73 | 4.7 | air |  |
| 3 | 212.97 | 4 | 1.48749 / 70.4 | element 2 |
| 4 | 49.84 | 3.89 | air |  |
| 5 | 105.52 | 4 | 1.48749 / 70.5 | element 3 |
| 6 | 42.92 | 6.49 | air |  |
| 7 | 541.6 | 4 | 1.48749 / 70.5 | element 4 |
| 8 | 42.92 | 14.85 | air |  |
| 9 | 55.28 | 5.42 | 1.71736 / 29.5 | element 5 |
| 10 | 105.92 | d10 | air |  |
| 11 | 89.88 | 2.93 | 1.804 / 46.6 | element 6 |
| 12 | 34.44 | 8.91 | 1.62014 / 63.5 | element 7 |
| 13 | -929.99 | 0.2 | air |  |
| 14 | 46.96 | 16.09 | 1.62014 / 63.5 | element 8 |
| 15 | -60.1 | 26.93 | 1.6134 / 44.3 | element 9 |
| 16 | 16.98 | 5.12 | 1.518 / 43.9 | element 10 |
| 17 | 167.81 | 2.15 | air |  |
| 18 | -563.86 | 2.94 | 1.606 / 43.9 | element 11 |
| 19 | -71.01 | 1 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -51.04 | 4.46 | 1.72825 / 28.4 | element 12 |
| 22 | -51.04 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.5 | mm | 0.134 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 49.65 | mm | 0.199 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 63.98 | mm | 0.256 | printed | Example 2 in text.md |
| f_4 | focal length | position 4 | 94.06 | mm | 0.376 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 22 is printed -50.04 and taken as -51.04. The text says that radii 21
  and 22 are the same in both examples, and the first example has two equal radii there. With it all
  four focal lengths are 0.2 to 0.3 % longer than printed; with the printed radius they are 1.1 to
  0.3 % too short.
- The small rest that remains is the same at all positions, so one number of the moving lens groups
  is probably printed with a small error that could not be located.
- The front of the lens looks at the photographic paper, 3.2 to 10.6 times as large as the original.
- The table was read by an AI from the text of the patent and traced before it was taken.
