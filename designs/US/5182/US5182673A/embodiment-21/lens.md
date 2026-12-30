# Zoom lens, 9 elements, 36.501 to 102.002 mm, f/2.85 to 5.8

- lens: US5182673A/embodiment-21
- source: US5182673A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.501 to 102.002
- f_number: 2.85 to 5.8
- half_field_deg: 31.65 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36.501 to 102.002 mm at f/2.85 to
5.8, with a half field of 31.65 to 11.75 degrees. The table gives 3 positions.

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
| 1 | 36.501 | 2.85 | 31.65 | 28.71 | 7.128553 |
| 2 | 61 | not given | not given | 11.254 | 17.48186 |
| 3 | 102.002 | 5.8 | 11.75 | 0.8 | 34.80874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103.619 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 33.579 | 2.357 | air |  |
| 3 | 38.362 | 3.228 | 1.84666 / 23.83 | element 2 |
| 4 | 174.058 | d4 | air |  |
| 5 | 19.672 | 4.696 | 1.51728 / 69.68 | element 3 |
| 6 | -125.873 | 1.601 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 21.454 | 3.536 | 1.52642 / 60.11 | element 4, asphere |
| 9 | -575.287 | 0.628 | air |  |
| 10 | -70.835 | 1.618 | 1.878 / 38.2 | element 5 |
| 11 | 15.667 | 3.686 | 1.48749 / 70.44 | element 6 |
| 12 | -77.586 | 13.073 | air |  |
| 13 | 153.113 | 2.212 | 1.60342 / 38.01 | element 7 |
| 14 | -83.41 | 11.591 | air |  |
| 15 | -13.505 | 0.8 | 1.6779 / 55.52 | element 8, asphere |
| 16 | 208.947 | 3.663 | 1.84666 / 23.83 | element 9 |
| 17 | -66.42 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.487009 | -6.41598E-06 | -3.71772E-08 | -1.48947E-11 | -1.77315E-12 |
| 15 | -0.473297 | -9.27525E-06 | -2.92442E-08 | -1.30713E-10 | 8.89361E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.501 | mm | 0.146 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 102.002 | mm | 0.408 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
