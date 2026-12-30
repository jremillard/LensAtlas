# Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.76 to 4.54

- lens: US7079326B2/embodiment-1
- source: US7079326B2
- example: Embodiment 1 of numeric values in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.76 to 4.54
- half_field_deg: 39.2 to 15.32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal apparatus". It has 8 elements and 4 aspheric surfaces. The focal length is 5.97 to 16.88 mm
at f/2.76 to 4.54, with a half field of 39.2 to 15.32 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.76 | 39.2 | 21.264 | 2.913 | 3.61 | 1.000607 |
| 2 | 10.05 | not given | not given | 8.776 | 7.525 | 3.605 | 0.9983476 |
| 3 | 16.88 | 4.54 | 15.32 | 1.5 | 15.72 | 3.101 | 0.9788976 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.817 | 1.67 | 1.7725 / 49.62 | element 1 |
| 2 | 7.903 | 3.31 | air |  |
| 3 | -244.273 | 1.61 | 1.53048 / 55.78 | element 2 |
| 4 | 9.234 | 2.74 | air | asphere |
| 5 | 17.55 | 2.14 | 1.7174 / 29.5 | element 3 |
| 6 | -5926.89 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.831 | 1.75 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 31.256 | 0.54 | air |  |
| 10 | 14.025 | 3.67 | 1.847 / 23.8 | element 5 |
| 11 | 5 | 2.95 | 1.4875 / 70.44 | element 6 |
| 12 | 56.891 | 0.11 | air |  |
| 13 | 69.906 | 2.82 | 1.53048 / 55.78 | element 7 |
| 14 | -216.903 | d14 | air | asphere |
| 15 | 29.711 | 1.62 | 1.53048 / 55.78 | element 8, asphere |
| 16 | -133.022 | d16 | air |  |
| 17 | infinity | 3.32 | 1.5168 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.8631E-04 | -5.00552E-06 | 4.18669E-07 | -2.46109E-08 | 6.13238E-10 | -1.7978E-12 | -2.00092E-13 | 2.66967E-15 |
| 8 | 0 | -7.56502E-05 | -7.14045E-07 | 7.72288E-09 | -7.59411E-10 | 0 | 0 | 0 | 0 |
| 14 | 0 | 3.63652E-04 | 1.13628E-05 | 7.96657E-07 | 3.84502E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -9.59689E-05 | 4.96504E-06 | -2.21147E-07 | 4.2523E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 1 of numeric values in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 1 of numeric values in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 1 of numeric values in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed -592.689. It is taken as -5926.89 (decimal point one place to
  the left in the print): only then do the three focal lengths agree and does the image stay in
  place.
- The table was read by an AI from the text of the patent and traced before it was taken.
