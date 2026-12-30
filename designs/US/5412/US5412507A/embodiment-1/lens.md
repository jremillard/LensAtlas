# Zoom lens, 17 elements, 36 to 102 mm, f/2.9

- lens: US5412507A/embodiment-1
- source: US5412507A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.9
- half_field_deg: 31.4 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Great aperture zoom lens". It has 17 elements and
2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.9, with a half field of 31.4 to 11.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d5 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|
| 1 | 36 | 31.4 | 2.8192 | 16.7145 | 12.7213 | 38.0002 |
| 2 | 60 | not given | 14.7415 | 9.0918 | 8.4218 | 46.8973 |
| 3 | 102 | 11.8 | 25.5566 | 1.9889 | 4.7097 | 53.9561 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.429 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 60.282 | 10.5 | 1.64 / 60 | element 2 |
| 3 | -349.791 | 0.1 | air |  |
| 4 | 37.535 | 6 | 1.64 / 60 | element 3 |
| 5 | 60.595 | d5 | air |  |
| 6 | 93.483 | 1.5 | 1.713 / 53.9 | element 4, asphere |
| 7 | 20.563 | 6.75 | air |  |
| 8 | -32.214 | 1.6 | 1.84042 / 43.3 | element 5 |
| 9 | 21.178 | 3.8 | 1.64831 / 33.7 | element 6 |
| 10 | 74.709 | 0.35 | air |  |
| 11 | 47.636 | 6.3 | 1.80458 / 25.5 | element 7 |
| 12 | -24.903 | 0.3 | air |  |
| 13 | -23.491 | 1.5 | 1.90265 / 35.7 | element 8 |
| 14 | -141.862 | d14 | air |  |
| 15 | 64.219 | 10 | 1.5168 / 64.1 | element 9 |
| 16 | -22.666 | 1.6 | 1.79631 / 40.9 | element 10 |
| 17 | -67.92 | 0.1 | air |  |
| 18 | 48.112 | 9 | 1.5168 / 64.1 | element 11 |
| 19 | -37.803 | 1.6 | 1.90265 / 35.7 | element 12 |
| 20 | -107.302 | d20 | air |  |
| 21 | 86.111 | 10 | 1.713 / 53.9 | element 13 |
| 22 | -26.067 | 1.8 | 1.79631 / 40.9 | element 14 |
| 23 | -52.027 | 0.1 | air |  |
| 24 | 35.133 | 6 | 1.62041 / 60.1 | element 15 |
| 25 | 920.837 | 5.05 | air |  |
| 26 | -49.155 | 1.8 | 1.84042 / 43.3 | element 16 |
| 27 | 36.265 | 4.3 | air |  |
| 28 | 70.352 | 3.6 | 1.5168 / 64.1 | element 17, asphere |
| 29 | -481.467 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 17.3962 | 3.3398E-06 | -3.611E-09 | 4.8118E-12 | 7.6895E-14 |
| 28 | -15.5378 | -2.0376E-06 | 7.174E-09 | -4.02E-11 | 1.0183E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.0002 | mm | 0.216 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.8973 | mm | 0.36 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 53.9561 | mm | 0.612 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it immediately in front of the third lens unit. It does not say at what
  distance, so surface 15 next to it is used.
- Misprint corrected: the radius of surface 16 is -22.666, the patent text has lost the minus sign.
  Only with it do the printed focal lengths and back focus follow at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
