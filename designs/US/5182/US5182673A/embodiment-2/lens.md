# Zoom lens, 10 elements, 36.505 to 102.032 mm, f/2.94 to 5.93

- lens: US5182673A/embodiment-2
- source: US5182673A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.505 to 102.032
- f_number: 2.94 to 5.93
- half_field_deg: 31.85 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36.505 to 102.032 mm at f/2.94 to
5.93, with a half field of 31.85 to 11.85 degrees. The table gives 3 positions.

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
| 1 | 36.505 | 2.94 | 31.85 | 29.189 | 7.282861 |
| 2 | 60.012 | not given | not given | 11.825 | 17.32634 |
| 3 | 102.032 | 5.93 | 11.85 | 0.719 | 35.28122 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.634 | 0.901 | 1.883 / 40.8 | element 1 |
| 2 | 30.331 | 1.302 | air |  |
| 3 | 32.705 | 4.127 | 1.84666 / 23.83 | element 2 |
| 4 | 155.989 | d4 | air |  |
| 5 | 21.215 | 6.017 | 1.61765 / 55.16 | element 3, asphere |
| 6 | -24.053 | 1.45 | 1.834 / 37.34 | element 4 |
| 7 | -105.946 | 0.855 | air |  |
| 8 | infinity | 0.868 | air | stop |
| 9 | 22.286 | 3.794 | 1.497 / 81.6 | element 5 |
| 10 | -73.311 | 2.077 | air |  |
| 11 | -45.16 | 2.481 | 1.90315 / 29.84 | element 6 |
| 12 | 15.975 | 0.488 | air |  |
| 13 | 17.177 | 6.581 | 1.62004 / 36.3 | element 7 |
| 14 | -12.539 | 0.859 | 1.7725 / 49.62 | element 8 |
| 15 | -31.745 | 20.308 | air |  |
| 16 | -10.904 | 0.824 | 1.497 / 81.61 | element 9, asphere |
| 17 | -73.312 | 2.064 | 1.84666 / 23.83 | element 10 |
| 18 | -38.005 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.035077 | -5.228067E-07 | -3.877944E-09 | 1.16951E-10 | 1.640908E-14 |
| 16 | -0.300459 | 5.721353E-06 | 7.199471E-08 | 6.221942E-10 | -4.087988E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.505 | mm | 0.146 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.012 | mm | 0.24 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.032 | mm | 0.408 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
