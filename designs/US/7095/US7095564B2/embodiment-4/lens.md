# Zoom lens, 10 elements, 4.425 to 20.35 mm, f/2.89 to 4.62

- lens: US7095564B2/embodiment-4
- source: US7095564B2
- example: Embodiment 4, tables 7 and 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.425 to 20.35
- f_number: 2.89 to 4.62
- half_field_deg: 39.55 to 9.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, lens unit, camera and portable
information terminal device". It has 10 elements and 4 aspheric surfaces. The focal length is 4.425
to 20.35 mm at f/2.89 to 4.62, with a half field of 39.55 to 9.62 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d11 | d18 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.425 | 1 | 8.095 | 4.494 | 7.045 | 0.800023 | 2.89 | 39.55 |
| 2 | 9.488 | 7.24 | 3.256 | 2.617 | 9.488 | 1.245994 | not given | not given |
| 3 | 20.35 | 14.505 | 1.2 | 1 | 12.498 | 0.7998797 | 4.62 | 9.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.183 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 22.306 | 2.46 | 1.7725 / 49.62 | element 2 |
| 3 | 129.168 | 0.1 | air |  |
| 4 | 19.54 | 1.9 | 1.7725 / 49.62 | element 3 |
| 5 | 44.088 | d5 | air |  |
| 6 | 31.255 | 0.84 | 1.835 / 42.98 | element 4, asphere |
| 7 | 3.826 | 2.1 | air |  |
| 8 | 143.581 | 2.45 | 1.76182 / 26.61 | element 5 |
| 9 | -5.555 | 0.74 | 1.835 / 42.98 | element 6 |
| 10 | -39.38 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.333 | 1.8 | 1.58913 / 61.25 | element 7, asphere |
| 13 | -152.107 | 0.23 | air |  |
| 14 | 7.167 | 2.74 | 1.48749 / 70.44 | element 8 |
| 15 | 14.162 | 0.85 | 1.84666 / 23.78 | element 9 |
| 16 | 4.894 | 0.24 | air |  |
| 17 | 5.782 | 2.02 | 1.48749 / 70.44 | element 10 |
| 18 | -13.873 | d18 | air | asphere |
| 19 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.84029E-04 | -4.83681E-06 | 1.03688E-07 | -1.32922E-09 |
| 10 | 0 | -5.53512E-04 | -2.57934E-05 | 1.05288E-06 | -1.31801E-07 |
| 12 | 0 | -2.23709E-04 | -8.7769E-07 | 3.19167E-07 | -1.93115E-08 |
| 18 | 0 | 8.00477E-04 | 2.50817E-06 | 5.14171E-07 | -1.09665E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.425 | mm | 0.0177 | printed | Embodiment 4, tables 7 and 8 in text.md |
| f_2 | focal length | position 2 | 9.488 | mm | 0.038 | printed | Embodiment 4, tables 7 and 8 in text.md |
| f_3 | focal length | position 3 | 20.35 | mm | 0.0814 | printed | Embodiment 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 of surface 12 is printed as "A.sub.10--1.93115", with a dash instead of the equals sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
