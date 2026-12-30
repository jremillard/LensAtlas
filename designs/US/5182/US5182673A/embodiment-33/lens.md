# Zoom lens, 9 elements, 36 to 101.997 mm, f/2.76 to 5.83

- lens: US5182673A/embodiment-33
- source: US5182673A
- example: Embodiment 33 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.997
- f_number: 2.76 to 5.83
- half_field_deg: 32.05 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36 to 101.997 mm at f/2.76 to 5.83,
with a half field of 32.05 to 11.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 2.76 | 32.05 | 26.971 | 7.090765 |
| 2 | 60.6 | not given | not given | 10.552 | 16.86248 |
| 3 | 101.997 | 5.83 | 11.8 | 0.8 | 33.30731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.808 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 35.376 | 1.25 | air |  |
| 3 | 37.789 | 3.752 | 1.84666 / 23.83 | element 2 |
| 4 | 242.292 | d4 | air |  |
| 5 | 19.171 | 9.588 | 1.56138 / 45.23 | element 3 |
| 6 | -29.928 | 0.8 | 1.762 / 40.26 | element 4 |
| 7 | -67.594 | 1.769 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 20.66 | 5.356 | 1.56965 / 49.39 | element 5, asphere |
| 10 | -20.354 | 2.142 | 1.84666 / 23.83 | element 6 |
| 11 | 28.493 | 12.776 | air |  |
| 12 | 55.303 | 9.134 | 1.7552 / 27.53 | element 7 |
| 13 | -12.964 | 1 | 1.8042 / 46.5 | element 8 |
| 14 | -106.695 | 5.462 | air |  |
| 15 | -14.359 | 1.2 | 1.8155 / 44.54 | element 9, asphere |
| 16 | -44.968 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.678334 | -3.65059E-06 | -9.23759E-08 | 6.93335E-10 | -7.90981E-12 |
| 15 | -0.722949 | -1.31179E-05 | 9.793E-09 | -2.77086E-10 | 1.46517E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 33 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 33 in text.md |
| f_3 | focal length | position 3 | 101.997 | mm | 0.408 | printed | Embodiment 33 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
