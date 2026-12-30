# Zoom lens, 10 elements, 36 to 102 mm, f/2.55 to 5.83

- lens: US5182673A/embodiment-26
- source: US5182673A
- example: Embodiment 26 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.55 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.55 to 5.83, with
a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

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
| 1 | 36 | 2.55 | 32.05 | 21.94 | 7.104355 |
| 2 | 60.6 | not given | not given | 8.677 | 16.95417 |
| 3 | 102 | 5.83 | 11.75 | 0.8 | 33.52509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.769 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 34.347 | 0.903 | air |  |
| 3 | 36.154 | 4.212 | 1.84666 / 23.83 | element 2 |
| 4 | 196.627 | d4 | air |  |
| 5 | 21.286 | 8.775 | 1.59551 / 39.22 | element 3 |
| 6 | -43.099 | 0.8 | 1.788 / 47.49 | element 4 |
| 7 | -121.542 | 0.1 | air |  |
| 8 | 24.645 | 3.429 | 1.56732 / 42.84 | element 5, asphere |
| 9 | -457.413 | 0.68 | air |  |
| 10 | -84.079 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 18.556 | 8.919 | 1.497 / 81.61 | element 7 |
| 12 | -36.681 | 1 | air |  |
| 13 | infinity | 11.791 | air | stop |
| 14 | -90.418 | 5.902 | 1.84666 / 23.83 | element 8 |
| 15 | -12.365 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -94.1 | 5.297 | air |  |
| 17 | -12.796 | 1 | 1.755 / 52.32 | element 10, asphere |
| 18 | -32.878 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.852202 | -1.07034E-05 | -5.05001E-08 | -9.70392E-11 | 6.86186E-14 |
| 17 | -0.312935 | 6.67373E-07 | 6.5676E-08 | -6.45361E-10 | 1.9994E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
