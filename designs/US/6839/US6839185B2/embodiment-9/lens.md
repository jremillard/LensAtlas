# Compact wide zoom lens for a digital camera, 5.97-14.1 mm, f/2.61, embodiment 9

- lens: US6839185B2/embodiment-9
- source: US6839185B2
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 14.07
- f_number: 2.61 to 4.05
- half_field_deg: 39.2 to 18.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 10 elements and 4 aspheric surfaces. The focal length is
5.97 to 14.07 mm at f/2.61 to 4.05, with a half field of 39.2 to 18.55 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.61 | 39.2 | 15.083 | 4.341 | 4.095 | 1.000647 |
| 2 | 9.17 | not given | not given | 6.475 | 7.749 | 4.671 | 0.9999262 |
| 3 | 14.07 | 4.05 | 18.55 | 1.929 | 15.776 | 2.898 | 1.000155 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.532 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 8.982 | 1.38 | air |  |
| 3 | 15.418 | 1.2 | 1.7433 / 49.33 | element 2 |
| 4 | 6.71 | 4.02 | air | asphere |
| 5 | 13.742 | 2.85 | 1.69895 / 30.05 | element 3 |
| 6 | -107.456 | 1 | 1.67003 / 47.2 | element 4 |
| 7 | 41.62 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 9.083 | 1.87 | 1.7725 / 49.62 | element 5, asphere |
| 10 | 88.412 | 1.8 | air |  |
| 11 | 12.891 | 1.45 | 1.84666 / 23.78 | element 6 |
| 12 | 5 | 2.57 | 1.62041 / 60.34 | element 7 |
| 13 | 6.891 | 0.41 | air |  |
| 14 | 15.116 | 1.63 | 1.48749 / 70.44 | element 8 |
| 15 | -27.872 | d15 | air | asphere |
| 16 | 21.495 | 1.69 | 1.713 / 53.94 | element 9, asphere |
| 17 | 283.403 | d17 | air |  |
| 18 | infinity | 1.43 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.65648E-04 | -7.69868E-06 | 3.21673E-07 | -1.69702E-08 | 6.3951E-10 | 3.39873E-12 | -4.70104E-13 | 5.69704E-15 |
| 9 | 0 | -1.20418E-04 | 4.09247E-07 | -1.17777E-07 | 3.33202E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 1.34801E-04 | 2.11761E-05 | -2.36142E-06 | 1.08818E-07 | 0 | 0 | 0 | 0 |
| 16 | 0 | 2.73069E-06 | 4.04193E-06 | -1.57711E-07 | 2.9591E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 9.17 | mm | 0.0367 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 14.07 | mm | 0.0563 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- At the short end the picture is not sharp beyond half the field with the printed numbers. The
  cause is probably a misprint in the row of surface 4; changes of `A10` or of `A12` both repair
  it, so the row was left as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
