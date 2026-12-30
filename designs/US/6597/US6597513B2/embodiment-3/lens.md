# Zoom lens, 8 elements, 8 to 22.2 mm, f/2.7 to 4.9

- lens: US6597513B2/embodiment-3
- source: US6597513B2
- example: Embodiment 3 (table 3) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 22.2
- f_number: 2.7 to 4.9
- half_field_deg: 31.6 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 8 to 22.2 mm at f/2.7 to 4.9, with a half field of 31.6 to
11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.7 | 31.6 | 17.19 | 5.17 | 4.12 | -0.006225406 |
| 2 | 13.5 | 3.6 | 19.2 | 7.84 | 11.29 | 3.67 | -0.007968127 |
| 3 | 22.2 | 4.9 | 11.9 | 2.49 | 20.31 | 3.01 | -0.01928361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.268 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 9.806 | 1.74 | air |  |
| 3 | 123.872 | 0.9 | 1.883 / 40.8 | element 2 |
| 4 | 17.456 | 1.62 | air |  |
| 5 | 14.55 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 55.59 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.556 | 2.75 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -21.441 | 0.2 | air | asphere |
| 10 | 25.907 | 2.74 | 1.834 / 37.2 | element 5 |
| 11 | -6.963 | 1.44 | 1.72825 / 28.5 | element 6 |
| 12 | 5.084 | d12 | air |  |
| 13 | 34.734 | 2.78 | 1.58913 / 61.2 | element 7, asphere |
| 14 | -21.73 | d14 | air | asphere |
| 15 | infinity | 2.7 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.588E-04 | -2.03E-06 | 0 |
| 9 | 0 | 2.1482E-04 | 0 | 0 |
| 13 | 0 | 4.0156E-04 | -5.7537E-06 | 3.7127E-08 |
| 14 | 0 | 5.4638E-04 | -7.2888E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 3 (table 3) in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | Embodiment 3 (table 3) in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | Embodiment 3 (table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the diaphragm no number: it is surface 7 here, and all later surfaces have one
  number more than in the patent.
- The patent prints the sixth order terms as -0.20300E-3, -0.57537E-3 and -0.72888E-3. They are ten
  to the -5: with them the light spots over the whole field are smaller than 0.007 mm at all three
  positions, as printed they are several millimeters wide.
- The back of the last plate is the image plane, within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
