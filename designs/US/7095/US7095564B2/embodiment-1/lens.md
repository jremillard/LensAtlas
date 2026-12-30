# Zoom lens, 10 elements, 4.326 to 20.414 mm, f/3.52 to 4.53

- lens: US7095564B2/embodiment-1
- source: US7095564B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.326 to 20.414
- f_number: 3.52 to 4.53
- half_field_deg: 40.18 to 9.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, lens unit, camera and portable
information terminal device". It has 10 elements and 3 aspheric surfaces. The focal length is 4.326
to 20.414 mm at f/3.52 to 4.53, with a half field of 40.18 to 9.6 degrees. The table gives 3
positions.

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

| position | focal length | d5 | d11 | d12 | d19 | d21 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.326 | 1 | 7.185 | 6.642 | 6.368 | 0.798553 | 3.52 | 40.18 |
| 2 | 9.398 | 6.38 | 2.913 | 3.31 | 9.713 | 0.793846 | not given | not given |
| 3 | 20.414 | 14.667 | 1.74 | 1 | 12.021 | 0.7783999 | 4.53 | 9.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.06 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 20.655 | 2.88 | 1.62299 / 58.12 | element 2 |
| 3 | 157.656 | 0.1 | air |  |
| 4 | 19.698 | 2.16 | 1.835 / 42.98 | element 3 |
| 5 | 49.597 | d5 | air |  |
| 6 | 27.058 | 0.85 | 1.835 / 42.98 | element 4, asphere |
| 7 | 4.143 | 2.03 | air |  |
| 8 | -16.044 | 0.8 | 1.8042 / 46.5 | element 5 |
| 9 | 9.968 | 0.43 | air |  |
| 10 | 9.067 | 1.8 | 1.80518 / 25.46 | element 6 |
| 11 | -32.711 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.138 | 2.72 | 1.58913 / 61.25 | element 7, asphere |
| 14 | -18.91 | 0.26 | air |  |
| 15 | 14.41 | 2.34 | 1.48749 / 70.44 | element 8 |
| 16 | -6.864 | 0.8 | 1.8061 / 33.27 | element 9 |
| 17 | 6.438 | 0.22 | air |  |
| 18 | 7.959 | 1.86 | 1.58913 / 61.25 | element 10 |
| 19 | -14.397 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.61833E-04 | -5.01151E-06 | 1.5634E-07 | -2.73133E-09 |
| 13 | 0 | -3.84894E-04 | -3.10686E-06 | 4.18913E-08 | -7.3519E-09 |
| 19 | 0 | 8.74485E-04 | 3.31797E-05 | -1.34631E-06 | 1.72647E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.326 | mm | 0.0173 | printed | Embodiment 1, tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 9.398 | mm | 0.0376 | printed | Embodiment 1, tables 1 and 2 in text.md |
| f_3 | focal length | position 3 | 20.414 | mm | 0.0817 | printed | Embodiment 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
