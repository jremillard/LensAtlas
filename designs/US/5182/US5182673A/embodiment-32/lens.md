# Zoom lens, 9 elements, 36 to 101.998 mm, f/2.79 to 5.83

- lens: US5182673A/embodiment-32
- source: US5182673A
- example: Embodiment 32 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.998
- f_number: 2.79 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36 to 101.998 mm at f/2.79 to 5.83,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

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
| 1 | 36 | 2.79 | 32.05 | 27.867 | 7.135926 |
| 2 | 60.6 | not given | not given | 10.886 | 16.75485 |
| 3 | 101.998 | 5.83 | 11.75 | 0.8 | 32.93897 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.718 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 31.613 | 0.854 | air |  |
| 3 | 33.068 | 4.443 | 1.78472 / 25.7 | element 2 |
| 4 | 814.262 | d4 | air |  |
| 5 | 20.278 | 6.324 | 1.53256 / 45.94 | element 3 |
| 6 | -39.688 | 3.415 | 1.788 / 47.49 | element 4 |
| 7 | -61.881 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 24.36 | 4.096 | 1.55671 / 58.56 | element 5, asphere |
| 10 | -27.498 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 53.547 | 16.539 | air |  |
| 12 | 124.097 | 7.596 | 1.7552 / 27.53 | element 7 |
| 13 | -12.399 | 1 | 1.883 / 40.8 | element 8 |
| 14 | -96.981 | 5.853 | air |  |
| 15 | -12.455 | 1.2 | 1.6516 / 58.4 | element 9, asphere |
| 16 | -37.922 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.72687 | -4.71044E-06 | -1.87939E-08 | -3.43989E-10 | -3.30003E-13 |
| 15 | -0.735749 | -1.89956E-05 | 1.99939E-08 | -7.55682E-10 | 3.13668E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 32 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 32 in text.md |
| f_3 | focal length | position 3 | 101.998 | mm | 0.408 | printed | Embodiment 32 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
