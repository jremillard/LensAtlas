# Zoom lens, 7 elements, 4.49 to 8.61 mm, f/2.88 to 4.06

- lens: US6968128B2/embodiment-1
- source: US6968128B2
- example: Numerical Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 8.61
- f_number: 2.88 to 4.06
- half_field_deg: 36.75 to 21.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
7 elements and 3 aspheric surfaces. The focal length is 4.49 to 8.61 mm at f/2.88 to 4.06, with a
half field of 36.75 to 21.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 2.88 | 36.75 | 7.57 | 2.22 | 2.64 | 1.503394 |
| 2 | 6.6 | not given | not given | 3.93 | 2.12 | 5.5 | 1.500906 |
| 3 | 8.61 | 4.06 | 21.25 | 2.13 | 2.18 | 8.2 | 1.503581 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.917 | 1.2 | 1.74013 / 49.2 | element 1 |
| 2 | 2.886 | 1.6 | air | asphere |
| 3 | 5.281 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 9.254 | d4 | air |  |
| 5 | infinity | 0.59 | air | stop |
| 6 | 4.312 | 2 | 1.68707 / 52.6 | element 3, asphere |
| 7 | -13.96 | 0.2 | air |  |
| 8 | 38.775 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.626 | d9 | air | asphere |
| 10 | 21.802 | 1.5 | 1.48749 / 70.2 | element 5 |
| 11 | -10.43 | d11 | air |  |
| 12 | 13.248 | 1.5 | 1.48749 / 70.2 | element 6 |
| 13 | -137.542 | 1 | air |  |
| 14 | infinity | 2.61 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.27013 | 3.61084E-03 | 3.06032E-05 | -1.41272E-06 | 1.48507E-07 |
| 6 | 0.583107 | -1.56459E-03 | -2.01242E-04 | -2.5376E-06 | 0 |
| 9 | 0 | 2.6583E-03 | -1.66959E-05 | -1.78743E-05 | 1.01857E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 6.6 | mm | 0.0264 | printed | Numerical Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 8.61 | mm | 0.0344 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the aspheric term A6 of surface 6 is printed as -2.01242E-06. With it the
  light at the edge of the beam misses the focus by more than a millimetre; with E-04 by a few
  hundredths. Embodiments 2 and 3 have terms of this size. -2.01242E-04 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
