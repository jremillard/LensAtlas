# Zoom lens, 7 elements, 39.13 to 101.915 mm, f/4.6 to 9

- lens: US5576891A/embodiment-27
- source: US5576891A
- example: Embodiment 27 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 101.915
- f_number: 4.6 to 9
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.13 to 101.915 mm at f/4.6 to 9, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.13 | 4.6 | 28.4 | 16.11 | 6.994715 |
| 2 | 63.136 | not given | not given | 7.71 | 31.01407 |
| 3 | 101.915 | 9 | 12 | 2.5 | 69.81518 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.481 | 2.05 | 1.60342 / 38.01 | element 1 |
| 2 | 20.084 | 1.97 | air |  |
| 3 | -16.014 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.455 | 3.86 | 1.58913 / 61.25 | element 3 |
| 5 | -18.712 | 0.1 | air |  |
| 6 | 46.331 | 3.73 | 1.58913 / 61.25 | element 4, asphere |
| 7 | -18.139 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -93.424 | 3.41 | 1.702 / 40.2 | element 5 |
| 10 | -19.861 | 2.3 | air | asphere |
| 11 | -14.289 | 1.5 | 1.7725 / 49.62 | element 6 |
| 12 | -392.408 | 3.18 | air |  |
| 13 | -19.337 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -40.376 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -8.12342 | -1.53469E-05 | -5.12555E-08 | -3.74477E-10 | -3.24038E-12 |
| 10 | 0.40866 | -7.12913E-06 | -1.57131E-07 | 1.3647E-09 | -9.3187E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 63.136 | mm | 0.253 | printed | Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 101.915 | mm | 0.408 | printed | Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the lens between surfaces 6 and 7 is printed as 1.58319. Used here: 1.58913, the
  glass with Abbe number 61.25. Then all focal lengths fit within 0.1 %; as printed they are 3 to 8
  % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
