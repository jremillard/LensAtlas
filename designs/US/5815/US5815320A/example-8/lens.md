# Zoom lens, 9 elements, 39.5 to 106 mm, f/3.9 to 8.2

- lens: US5815320A/example-8
- source: US5815320A
- example: Example 8 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 106
- f_number: 3.9 to 8.2
- half_field_deg: 28.7 to 11.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 39.5 to 106 mm at f/3.9 to 8.2, with a half field of 28.7 to 11.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.5 | 3.9 | 28.7 | 1 | 3.77 | 17.6 | 8.423967 |
| 2 | 74.843 | not given | not given | 10.4 | 3.22 | 5.56 | 38.10589 |
| 3 | 106 | 8.2 | 11.55 | 12.07 | 4.62 | 0.88 | 63.87735 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.812 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -134.12 | 0.15 | air |  |
| 3 | 38.199 | 2.3 | 1.713 / 53.8 | element 2 |
| 4 | -67.729 | d4 | air |  |
| 5 | -26.178 | 1.2 | 1.60311 / 60.7 | element 3 |
| 6 | -24.169 | 0.7 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -16.303 | 0.8 | 1.60311 / 60.7 | element 4 |
| 9 | 27.958 | 0.93 | air |  |
| 10 | 19.562 | 2.5 | 1.84666 / 23.8 | element 5 |
| 11 | 207.838 | 1.71 | air |  |
| 12 | 27.87 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 10.519 | 5.17 | 1.58313 / 59.4 | element 7 |
| 14 | -19.977 | d14 | air | asphere |
| 15 | -19.484 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -15.781 | 1.54 | air |  |
| 17 | -16.814 | 1.3 | 1.713 / 53.8 | element 9 |
| 18 | 920.971 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 14 | 0 | -3.20541E-05 | 3.07948E-05 | 2.30241E-07 | -2.37021E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 106 | mm | 0.424 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 36.11, 58.97 and 101.58 as focal lengths over the variable spaces. They belong
  to another example (6): the numbers of the heading, used here, follow from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
