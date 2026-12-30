# Zoom lens, 9 elements, 35.999 to 101.994 mm, f/2.63 to 5.72

- lens: US5182673A/embodiment-24
- source: US5182673A
- example: Embodiment 24 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.999 to 101.994
- f_number: 2.63 to 5.72
- half_field_deg: 32.1 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 35.999 to 101.994 mm at f/2.63 to
5.72, with a half field of 32.1 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 35.999 | 2.63 | 32.1 | 27.671 | 7.134456 |
| 2 | 60.6 | not given | not given | 10.812 | 17.17934 |
| 3 | 101.994 | 5.72 | 11.75 | 0.8 | 34.08064 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.646 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 34.451 | 1.962 | air |  |
| 3 | 38.127 | 3.846 | 1.84666 / 23.83 | element 2 |
| 4 | 135.124 | d4 | air |  |
| 5 | 19.38 | 6.651 | 1.56013 / 47.09 | element 3 |
| 6 | -527.865 | 0.8 | air |  |
| 7 | 20.824 | 4.502 | 1.5231 / 50.95 | element 4, asphere |
| 8 | -74.899 | 0.23 | air |  |
| 9 | -61.063 | 1 | 1.8503 / 32.18 | element 5 |
| 10 | 13.238 | 4.433 | 1.48749 / 70.44 | element 6 |
| 11 | -102.437 | 1.646 | air |  |
| 12 | infinity | 15.742 | air | stop |
| 13 | 83.028 | 4.838 | 1.74 / 28.24 | element 7 |
| 14 | -27.938 | 1 | 1.8042 / 46.5 | element 8 |
| 15 | -408.8 | 6.688 | air |  |
| 16 | -13.369 | 1 | 1.497 / 81.61 | element 9, asphere |
| 17 | -114.746 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.494716 | -6.62718E-06 | -3.72473E-08 | -1.36371E-10 | -2.08334E-13 |
| 16 | -0.191188 | 1.12799E-05 | 2.22942E-07 | -1.76482E-09 | 8.54466E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.999 | mm | 0.144 | printed | Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 101.994 | mm | 0.408 | printed | Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness behind surface 3 is printed as 3.486. Used here: 3.846. With it all three focal
  lengths agree within 0.02 %; as printed they are 0.2 to 0.5 % too long.
- The table was read by an AI from the text of the patent and traced before it was taken.
