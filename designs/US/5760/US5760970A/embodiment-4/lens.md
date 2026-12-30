# Zoom lens, 6 elements, 38.1 to 116.52 mm, f/5 to 10

- lens: US5760970A/embodiment-4
- source: US5760970A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.1 to 116.52
- f_number: 5 to 10
- half_field_deg: 29 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 6
elements and 4 aspheric surfaces. The focal length is 38.1 to 116.52 mm at f/5 to 10, with a half
field of 29 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 38.1 | 5 | 29 | 3.247 | 16.772 | 7.802621 |
| 2 | 68 | 6.9 | 17.9 | 11.861 | 7.865 | 33.381429 |
| 3 | 116.52 | 10 | 10.6 | 18.35 | 2.574 | 73.023722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.173 | 4.199 | 1.84666 / 23.83 | element 1 |
| 2 | 15.965 | 0.1 | air |  |
| 3 | 11.864 | 3.019 | 1.51742 / 52.15 | element 2, asphere |
| 4 | 20.558 | d4 | air |  |
| 5 | infinity | 1.594 | air | stop |
| 6 | -10.475 | 2.845 | 1.834 / 37.34 | element 3 |
| 7 | -17.44 | 0.1 | air | asphere |
| 8 | 38.134 | 3.333 | 1.48749 / 70.44 | element 4 |
| 9 | -11.815 | d9 | air | asphere |
| 10 | -23.676 | 3.484 | 1.68893 / 31.16 | element 5 |
| 11 | -17.817 | 0.8 | air | asphere |
| 12 | -15.008 | 1.6 | 1.62041 / 60.34 | element 6 |
| 13 | 204.996 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.16689 | -3.37964E-06 | -4.18889E-08 | 3.57489E-10 | -3.91696E-12 |
| 7 | -0.97484 | -8.62646E-07 | 1.66534E-06 | -9.15615E-08 | 1.95259E-09 |
| 9 | -0.31011 | 5.5029E-05 | -1.40617E-06 | 8.81296E-08 | -1.85552E-09 |
| 11 | -0.45746 | -4.63952E-05 | 1.01851E-07 | -1.03655E-09 | 3.01739E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.1 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.4 | mm | 0.134 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 116.52 | mm | 0.466 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.06 | mm | 0.292 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  3: A6, A8, A10; surface 7: A6, A8, A10; surface 9: A6, A8, A10; surface 11: A6, A8, A10). They
  have the signs and sizes of the other embodiments. With all printed terms the light on the axis is
  less sharp at the long positions than in the other embodiments (rms radius up to 0.10 mm). One
  digit may be a misprint, but no single change makes all positions sharp.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
