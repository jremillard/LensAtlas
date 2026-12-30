# Zoom lens, 9 elements, 36.502 to 102.013 mm, f/2.88 to 5.88

- lens: US5182673A/embodiment-6
- source: US5182673A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.502 to 102.013
- f_number: 2.88 to 5.88
- half_field_deg: 31.8 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 3 aspheric surfaces. The focal length is 36.502 to 102.013 mm at f/2.88 to
5.88, with a half field of 31.8 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.502 | 2.88 | 31.8 | 28.251 | 7.114106 |
| 2 | 61.007 | not given | not given | 11.081 | 17.34319 |
| 3 | 102.013 | 5.88 | 11.7 | 0.8 | 34.45725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.11 | 0.8 | 1.883 / 40.8 | element 1, asphere |
| 2 | 33.97 | 1.781 | air |  |
| 3 | 38.217 | 3.334 | 1.847 / 23.9 | element 2 |
| 4 | 242.958 | d4 | air |  |
| 5 | 20.025 | 5.539 | 1.56743 / 67.8 | element 3 |
| 6 | -42.408 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | -133.825 | 1.26 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 22.793 | 3.373 | 1.497 / 81.6 | element 5, asphere |
| 10 | -106.185 | 1.692 | air |  |
| 11 | -57.483 | 1.8 | 1.883 / 40.8 | element 6 |
| 12 | 15.236 | 0.1 | air |  |
| 13 | 15.335 | 7.904 | 1.53408 / 50.08 | element 7 |
| 14 | -33.771 | 21.829 | air |  |
| 15 | -13.078 | 0.8 | 1.497 / 81.6 | element 8, asphere |
| 16 | 106.335 | 2.938 | 1.847 / 23.9 | element 9 |
| 17 | -187.702 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.588739 | 1.29321E-07 | -6.21585E-10 | 8.35106E-12 | -2.35341E-14 |
| 9 | -0.635545 | -1.04648E-05 | -5.14854E-08 | 1.94275E-10 | -1.6552E-12 |
| 15 | -0.312535 | 1.82059E-06 | -9.8824E-08 | 6.6371E-10 | -4.1154E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.502 | mm | 0.146 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 61.007 | mm | 0.244 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102.013 | mm | 0.408 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
