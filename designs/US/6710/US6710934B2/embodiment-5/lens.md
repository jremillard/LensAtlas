# Zoom lens, 7 elements, 5.91 to 17.08 mm, f/2.87 to 5.01

- lens: US6710934B2/embodiment-5
- source: US6710934B2
- example: Fifth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.08
- f_number: 2.87 to 5.01
- half_field_deg: 30.285 to 10.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 5.91 to 17.08 mm at f/2.87 to 5.01, with a
half field of 30.285 to 10.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.91 | 2.87 | 30.285 | 16.306 | 5.217 | 2.683 | 1.707729 |
| 2 | 11.5 | 3.94 | 16.095 | 6.004 | 11.756 | 2.683 | 1.705323 |
| 3 | 17.08 | 5.01 | 10.94 | 2.45 | 18.275 | 2.683 | 1.70187 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.34 | 1.3 | 1.806 / 40.7 | element 1 |
| 2 | 5.233 | 1.65 | air | asphere |
| 3 | 9.189 | 2.03 | 1.847 / 23.8 | element 2 |
| 4 | 30.911 | d4 | air |  |
| 5 | infinity | 0.65 | air | stop |
| 6 | 8.253 | 2.72 | 1.515 / 63.1 | element 3, asphere |
| 7 | -14.206 | 0.1 | air |  |
| 8 | 11.541 | 1.97 | 1.804 / 46.5 | element 4 |
| 9 | -5.292 | 0.6 | 1.648 / 33.8 | element 5 |
| 10 | 4.439 | d10 | air |  |
| 11 | 38.797 | 1.73 | 1.515 / 63.1 | element 6 |
| 12 | -16.618 | d12 | air | asphere |
| 13 | infinity | 2.35 | 1.517 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.649217 | -3.99494E-05 | 3.72675E-07 | -6.3937E-08 | -1.65169E-10 |
| 6 | -3.118592 | -2.21615E-04 | -3.03817E-05 | 1.36226E-06 | -1.23324E-07 |
| 12 | -30.793494 | -6.43456E-04 | 2.28798E-05 | -3.68614E-07 | -2.60155E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | Fifth embodiment in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | Fifth embodiment in text.md |
| f_3 | focal length | position 3 | 17.08 | mm | 0.0683 | printed | Fifth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
