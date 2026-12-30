# Zoom lens, 9 elements, 39.13 to 174.73 mm, f/5.76 to 13.18

- lens: US6940663B2/example-1
- source: US6940663B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 174.73
- f_number: 5.76 to 13.18
- half_field_deg: 28.95 to 7.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 39.13 to 174.73 mm at f/5.76 to 13.18, with a half field of
28.95 to 7.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.13 | 5.76 | 28.95 | 2.35 | 1.02 | 12.75 | 9.785357 |
| 2 | 82.68 | not given | not given | 10 | 0.9 | 5.23 | 35.0223 |
| 3 | 174.73 | 13.18 | 7.05 | 13.76 | 1.54 | 0.82 | 87.15005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.851 | 0.9 | 1.805181 / 25.4 | element 1 |
| 2 | -53.249 | 0.15 | air |  |
| 3 | 21.532 | 2.7 | 1.48749 / 70.2 | element 2 |
| 4 | -95.618 | d4 | air |  |
| 5 | -22.243 | 0.8 | 1.800999 / 35 | element 3 |
| 6 | 84.168 | 1.8 | 1.84666 / 23.8 | element 4 |
| 7 | -28.535 | d7 | air |  |
| 8 | -34.916 | 2.2 | 1.51633 / 64.1 | element 5 |
| 9 | -10.225 | 0.8 | 1.834 / 37.2 | element 6 |
| 10 | -31.256 | 1.48 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 60.753 | 3.1 | 1.51948 / 61.8 | element 7 |
| 13 | -14.243 | d13 | air | asphere |
| 14 | -56.334 | 2.7 | 1.58306 / 30.2 | element 8 |
| 15 | -29.802 | 2.73 | air | asphere |
| 16 | -10.581 | 1.2 | 1.651597 / 58.5 | element 9 |
| 17 | 220.776 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 5.72717E-05 | 2.84551E-07 | -9.50949E-09 | 1.14519E-10 |
| 15 | 0 | -9.52128E-05 | -3.93955E-07 | 7.34778E-10 | -5.70709E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 82.68 | mm | 0.331 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 174.73 | mm | 0.699 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The row of surface 11 is printed as "R11 = variable"; as in the other examples it is the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
