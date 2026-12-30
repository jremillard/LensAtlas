# Zoom lens, 10 elements, 36.005 to 102.03 mm, f/3.42 to 5.84

- lens: US5270865A/embodiment-1
- source: US5270865A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.005 to 102.03
- f_number: 3.42 to 5.84
- half_field_deg: 32.3 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 36.005 to 102.03 mm at f/3.42 to 5.84, with a half field of
32.3 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 36.005 | 3.42 | 32.3 | 21.9 | 4.82 | 13.613 | 7.087515 |
| 2 | 62.013 | not given | not given | 8.181 | 8.303 | 10.13 | 17.56873 |
| 3 | 102.03 | 5.84 | 11.7 | 0.8 | 11.395 | 7.038 | 33.8099 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.573 | 1.2 | 1.755 / 52.32 | element 1 |
| 2 | 30.153 | 3.448 | 1.84666 / 23.83 | element 2 |
| 3 | 76.756 | d3 | air |  |
| 4 | 20.708 | 4.998 | 1.60738 / 56.71 | element 3 |
| 5 | -237.431 | 0.1 | air |  |
| 6 | 30.143 | 3.237 | 1.62374 / 47.05 | element 4, asphere |
| 7 | -293.787 | 0.607 | air |  |
| 8 | -151.722 | 0.8 | 1.84666 / 23.83 | element 5 |
| 9 | 19.892 | 4.944 | 1.56732 / 42.84 | element 6 |
| 10 | -51.415 | d10 | air |  |
| 11 | infinity | 1.678 | air | stop |
| 12 | -28.975 | 2.204 | 1.834 / 37.34 | element 7 |
| 13 | 17.105 | 3.428 | 1.64769 / 33.84 | element 8 |
| 14 | -19.784 | d14 | air |  |
| 15 | -12.538 | 1.2 | 1.755 / 52.32 | element 9 |
| 16 | -123.793 | 4.155 | 1.84666 / 23.83 | element 10 |
| 17 | -34.084 | d17 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.331628 | -1.597494E-05 | -4.719732E-08 | -1.09883E-10 | 4.774242E-13 |
| 17 | 3.122429 | -2.393576E-06 | 3.985625E-08 | -1.896888E-10 | 9.84618E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.005 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 62.013 | mm | 0.248 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.03 | mm | 0.408 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
