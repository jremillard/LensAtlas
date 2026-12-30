# Zoom lens, 10 elements, 36 to 101.999 mm, f/2.57 to 5.83

- lens: US5182673A/embodiment-25
- source: US5182673A
- example: Embodiment 25 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.999
- f_number: 2.57 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 101.999 mm at f/2.57 to 5.83,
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
| 1 | 36 | 2.57 | 32.05 | 21.469 | 7.09713 |
| 2 | 60.6 | not given | not given | 8.502 | 17.0177 |
| 3 | 101.999 | 5.83 | 11.75 | 0.8 | 33.71406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.418 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 33.751 | 1.016 | air |  |
| 3 | 35.79 | 3.918 | 1.84666 / 23.83 | element 2 |
| 4 | 183.457 | d4 | air |  |
| 5 | 22.336 | 7.558 | 1.58144 / 40.89 | element 3 |
| 6 | -46.965 | 0.8 | 1.816 / 46.57 | element 4 |
| 7 | -103.565 | 0.1 | air |  |
| 8 | 25.009 | 6.61 | 1.58215 / 42.03 | element 5, asphere |
| 9 | -573.108 | 0.59 | air |  |
| 10 | -74.148 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 17.355 | 3.984 | 1.497 / 81.61 | element 7 |
| 12 | -50.013 | 1.083 | air |  |
| 13 | infinity | 12.848 | air | stop |
| 14 | 150.426 | 7.784 | 1.80518 / 25.46 | element 8 |
| 15 | -12.741 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -120.777 | 5.285 | air |  |
| 17 | -14.088 | 1 | 1.741 / 52.6 | element 10, asphere |
| 18 | -49.932 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.522658 | -7.7355E-06 | -2.70623E-08 | -5.88723E-11 | 2.17269E-14 |
| 17 | -0.285776 | 7.43424E-06 | 9.05181E-08 | -5.57416E-10 | 3.12948E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 25 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 101.999 | mm | 0.408 | printed | Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
