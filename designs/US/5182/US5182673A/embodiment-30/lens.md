# Zoom lens, 10 elements, 36 to 102.001 mm, f/2.63 to 5.8

- lens: US5182673A/embodiment-30
- source: US5182673A
- example: Embodiment 30 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.001
- f_number: 2.63 to 5.8
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 102.001 mm at f/2.63 to 5.8,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 2.63 | 32.05 | 27.034 | 7.087161 |
| 2 | 60.6 | not given | not given | 10.575 | 16.89951 |
| 3 | 102.001 | 5.8 | 11.75 | 0.8 | 33.40944 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.426 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 37.063 | 1.958 | air |  |
| 3 | 40.831 | 3.925 | 1.84666 / 23.83 | element 2 |
| 4 | 174.899 | d4 | air |  |
| 5 | 21.716 | 6.452 | 1.62004 / 36.3 | element 3 |
| 6 | -328.224 | 0.27 | air |  |
| 7 | 25.296 | 6.955 | 1.62 / 62.19 | element 4, asphere |
| 8 | -36.867 | 0.8 | 1.7618 / 26.91 | element 5 |
| 9 | 150.371 | 0.512 | air |  |
| 10 | 533.144 | 1 | 1.8503 / 32.18 | element 6 |
| 11 | 12.879 | 3.818 | 1.497 / 81.61 | element 7 |
| 12 | -212.922 | 1.127 | air |  |
| 13 | infinity | 13.649 | air | stop |
| 14 | 107.999 | 7.756 | 1.80518 / 25.46 | element 8 |
| 15 | -14.599 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -91.917 | 4.744 | air |  |
| 17 | -16.046 | 1 | 1.8042 / 46.5 | element 10, asphere |
| 18 | -58.721 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.412064 | -6.36334E-06 | -3.18857E-08 | 3.93288E-11 | -4.37658E-13 |
| 17 | -0.006337 | 1.44468E-05 | 1.0903E-07 | -4.68677E-10 | 2.95538E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 30 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 30 in text.md |
| f_3 | focal length | position 3 | 102.001 | mm | 0.408 | printed | Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
