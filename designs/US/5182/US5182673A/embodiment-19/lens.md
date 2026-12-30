# Zoom lens, 9 elements, 36.505 to 102.021 mm, f/2.91 to 5.9

- lens: US5182673A/embodiment-19
- source: US5182673A
- example: Embodiment 19 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.505 to 102.021
- f_number: 2.91 to 5.9
- half_field_deg: 31.7 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36.505 to 102.021 mm at f/2.91 to
5.9, with a half field of 31.7 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.505 | 2.91 | 31.7 | 30.256 | 7.09803 |
| 2 | 61 | not given | not given | 11.837 | 16.96017 |
| 3 | 102.021 | 5.9 | 11.75 | 0.8 | 33.47408 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.278 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 37.452 | 2.245 | air |  |
| 3 | 42.209 | 3.274 | 1.84666 / 23.83 | element 2 |
| 4 | 244.847 | d4 | air |  |
| 5 | 18.173 | 5.024 | 1.48749 / 70.44 | element 3 |
| 6 | -128.963 | 1.079 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 20.967 | 3.407 | 1.53113 / 62.07 | element 4, asphere |
| 9 | -159.08 | 0.263 | air |  |
| 10 | -78.43 | 3.364 | 1.883 / 40.8 | element 5 |
| 11 | 14.656 | 3.66 | 1.497 / 81.61 | element 6 |
| 12 | -93.568 | 16.343 | air |  |
| 13 | 91.451 | 2.314 | 1.62536 / 35.58 | element 7 |
| 14 | -144.274 | 5.281 | air |  |
| 15 | -13.015 | 0.8 | 1.755 / 52.32 | element 8, asphere |
| 16 | 146.204 | 4.091 | 1.84666 / 23.83 | element 9 |
| 17 | -57.719 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.645038 | -8.0792E-06 | -7.31451E-08 | 9.16236E-11 | -3.05563E-12 |
| 15 | -0.578376 | -1.276679E-05 | -4.9892E-08 | 1.34934E-10 | -8.57869E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.505 | mm | 0.146 | printed | Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 102.021 | mm | 0.408 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
