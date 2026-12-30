# Zoom lens, 10 elements, 36.001 to 102.007 mm, f/2.57 to 5.83

- lens: US5182673A/embodiment-29
- source: US5182673A
- example: Embodiment 29 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 102.007
- f_number: 2.57 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36.001 to 102.007 mm at f/2.57 to
5.83, with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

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
| 1 | 36.001 | 2.57 | 32.05 | 23.036 | 7.088655 |
| 2 | 60.6 | not given | not given | 9.087 | 16.92222 |
| 3 | 102.007 | 5.83 | 11.75 | 0.8 | 33.47105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.938 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 34.765 | 1.129 | air |  |
| 3 | 37.002 | 4.157 | 1.84666 / 23.83 | element 2 |
| 4 | 185.059 | d4 | air |  |
| 5 | 21.633 | 7.653 | 1.57845 / 41.71 | element 3 |
| 6 | -344.323 | 0.1 | air |  |
| 7 | 26.543 | 5.563 | 1.60801 / 46.21 | element 4, asphere |
| 8 | -26.746 | 0.8 | 1.7725 / 49.62 | element 5 |
| 9 | 610.086 | 0.374 | air |  |
| 10 | -772.511 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 16.7 | 7.858 | 1.51728 / 69.68 | element 7 |
| 12 | -34.806 | 1 | air |  |
| 13 | infinity | 11.826 | air | stop |
| 14 | -56.799 | 6.51 | 1.84666 / 23.83 | element 8 |
| 15 | -12.097 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -58.249 | 4.84 | air |  |
| 17 | -13.117 | 1 | 1.755 / 52.32 | element 10, asphere |
| 18 | -34.901 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.675311 | -8.87604E-06 | -3.26562E-08 | -3.69942E-12 | 1.36526E-13 |
| 17 | -0.35457 | -6.79994E-07 | 6.19477E-08 | -6.53467E-10 | 2.16957E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.001 | mm | 0.144 | printed | Embodiment 29 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 102.007 | mm | 0.408 | printed | Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
