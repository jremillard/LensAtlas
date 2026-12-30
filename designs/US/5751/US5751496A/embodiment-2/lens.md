# Zoom lens, embodiment 2

- lens: US5751496A/embodiment-2
- source: US5751496A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.95
- half_field_deg: 30.35 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 3 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.95, with a half
field of 30.35 to 3.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.35 | 0.16 | 2.32 | 0.71 | 0.17 | 0.5729691 |
| 2 | 3.43 | not given | not given | 1.56 | 0.92 | 0.31 | 0.57 | 0.5708567 |
| 3 | 10 | 2.95 | 3.35 | 2.38 | 0.1 | 0.74 | 0.17 | 0.5709276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0827 | 0.1707 | 1.92307 / 18.9 | element 1 |
| 2 | 3.3575 | 1.1341 | 1.874 / 35.3 | element 2 |
| 3 | -16.1214 | 0.0366 | air |  |
| 4 | 2.8929 | 0.4878 | 1.834 / 37.2 | element 3 |
| 5 | 5.8498 | d5 | air |  |
| 6 | 5.2732 | 0.122 | 1.883 / 40.8 | element 4 |
| 7 | 0.9313 | 0.4839 | air |  |
| 8 | -1.1043 | 0.122 | 1.6516 / 58.5 | element 5 |
| 9 | 1.4818 | 0.3976 | 1.84666 / 23.8 | element 6 |
| 10 | -15.3065 | d10 | air |  |
| 11 | 1.34447 | 0.5732 | 1.6691 / 55.4 | element 7, asphere |
| 12 | -16.067 | 0.1707 | air |  |
| 13 | infinity | 0.2195 | air | stop |
| 14 | 2.3854 | 0.122 | 1.92286 / 20.9 | element 8 |
| 15 | 1.2059 | d15 | air |  |
| 16 | 1.29378 | 0.5341 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -2.42866 | d17 | air | asphere |
| 18 | 3.4768 | 0.122 | 1.84666 / 23.8 | element 10 |
| 19 | 1.405 | 0.4268 | air |  |
| 20 | infinity | 0.8537 | 1.51633 / 64.2 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -0.737073 | -1.29443E-02 | -3.46986E-03 |
| 16 | -0.677744 | -7.77956E-02 | -3.74328E-02 |
| 17 | 1.36784 | 9.10119E-03 | -9.52233E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 3.43 | mm | 0.0137 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table was read by an AI from the text of the patent and traced before it was taken.
