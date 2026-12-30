# Zoom lens, 10 elements, 36.496 to 101.979 mm, f/2.87 to 5.82

- lens: US5182673A/embodiment-3
- source: US5182673A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.496 to 101.979
- f_number: 2.87 to 5.82
- half_field_deg: 31.9 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36.496 to 101.979 mm at f/2.87 to
5.82, with a half field of 31.9 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36.496 | 2.87 | 31.9 | 28.852 | 7.128255 |
| 2 | 59.992 | not given | not given | 11.826 | 16.83309 |
| 3 | 101.979 | 5.82 | 11.7 | 0.938 | 34.17516 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.698 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 37.077 | 0.928 | air |  |
| 3 | 39.268 | 3.589 | 1.84666 / 23.83 | element 2 |
| 4 | 467.492 | d4 | air |  |
| 5 | 21.197 | 6.6 | 1.63854 / 55.45 | element 3 |
| 6 | -31.186 | 0.8 | 1.834 / 37.34 | element 4 |
| 7 | -177.85 | 1.478 | air |  |
| 8 | infinity | 1.685 | air | stop |
| 9 | 18.309 | 3.731 | 1.497 / 81.6 | element 5, asphere |
| 10 | -75.042 | 1.184 | air |  |
| 11 | -40.565 | 0.888 | 1.8503 / 32.18 | element 6 |
| 12 | 14.872 | 0.1 | air |  |
| 13 | 14.646 | 10 | 1.59551 / 39.22 | element 7 |
| 14 | -12.062 | 1.435 | 1.816 / 46.57 | element 8 |
| 15 | -23.162 | 11.152 | air |  |
| 16 | -12.511 | 6.131 | 1.755 / 52.32 | element 9 |
| 17 | 76.754 | 3.756 | 1.84666 / 23.83 | element 10 |
| 18 | -85.092 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.179177 | -3.612813E-06 | 3.874821E-09 | 2.971765E-10 | 1.76706E-12 |
| 18 | -0.718998 | -1.85024E-06 | -3.234995E-08 | 3.320808E-10 | -6.586454E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.496 | mm | 0.146 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 59.992 | mm | 0.24 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.979 | mm | 0.408 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 17 is printed as -76.754. Used here: +76.754. Only with plus the three
  printed focal lengths follow (with minus: 37.3, 62.7 and 111.2 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
