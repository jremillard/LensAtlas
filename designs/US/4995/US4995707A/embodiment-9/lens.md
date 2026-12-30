# Zoom lens for a video camera, 6 elements, 9 to 54 mm, f/2.8

- lens: US4995707A/embodiment-9
- source: US4995707A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a video camera, with a picture height of 4.2 mm. 6 elements, 4 aspheric
surfaces. The parts in front of the stop move, the group behind it stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 2.515 | 8.43 | 33.274 | 28.0609 |
| 2 | 22 | 2.8 | not given | 26.524 | 8.673 | 9.022 | 28.0611 |
| 3 | 54 | 2.8 | 4.45 | 40.381 | 3.299 | 0.539 | 28.0605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.641 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 25.605 | 2.878 | air |  |
| 3 | 28.2162 | 10.4998 | 1.60729 / 49.19 | element 2 |
| 4 | -129.944 | d4 | air |  |
| 5 | -19.4397 | 0.6877 | 1.86300 / 41.53 | element 3 |
| 6 | 17.7928 | d6 | air | asphere |
| 7 | -39.3284 | 2.2979 | 1.84666 / 23.78 | element 4, asphere |
| 8 | -17.9568 | d8 | air |  |
| 9 | infinity | 13.0428 | air | stop |
| 10 | -9.4649 | 0.9 | 1.84666 / 23.78 | element 5 |
| 11 | -17.8283 | 0.2771 | air | asphere |
| 12 | 28.7807 | 3.9688 | 1.60311 / 60.70 | element 6 |
| 13 | -10.209 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.4161E-04 | 8.7747E-07 | -1.2202E-08 | 0 |
| 7 | 0 | -2.4592E-05 | 5.439E-07 | 7.6752E-09 | 0 |
| 11 | 0 | 0 | 0 | 4.1303E-08 | -7.0272E-10 |
| 13 | 0 | 1.7675E-04 | 4.1044E-07 | -1.8538E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -0.18538E-7 for G (A8) of surface 13. It is taken as -0.18538E-8: with it the
  blur on the axis at full aperture falls from 0.3 mm to less than 0.04 mm at all three positions.
- The patent does not print the distance of the image. The last thickness is calculated: 28.061,
  28.061, 28.060 mm at the 3 positions. It stays the same, which supports the table.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
