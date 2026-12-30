# Zoom lens, embodiment 1

- lens: US5900991A/embodiment-1
- source: US5900991A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.061 to 66.798
- f_number: 4.12 to 9.46
- half_field_deg: 35.97 to 17.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact wide-angle zoom lens
system". It has 7 elements and 1 aspheric surface. The focal length is 29.061 to 66.798 mm at f/4.12
to 9.46, with a half field of 35.97 to 17.97 degrees. The table gives 2 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 29.061 | 4.12 | 35.97 | 8.126 | 7.729 |
| 2 | 66.798 | 9.46 | 17.97 | 2.2 | 41.639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.565 | 2 | 1.8061 / 40.73 | element 1 |
| 2 | -114.286 | 0.52 | air | asphere |
| 3 | 18.668 | 3.5 | 1.84666 / 23.78 | element 2 |
| 4 | 13.87 | 3.5 | 1.51823 / 58.96 | element 3 |
| 5 | -13.69 | 0.15 | air |  |
| 6 | 40.11 | 1.59 | 1.497 / 81.61 | element 4 |
| 7 | -23.136 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -37.453 | 2.2 | 1.76182 / 26.55 | element 5 |
| 10 | -13.79 | 1.71 | air |  |
| 11 | -12.62 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -386.1 | 3.44 | air |  |
| 13 | -10.594 | 1 | 1.8042 / 46.5 | element 7 |
| 14 | -20.961 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 200 | 1.265577935248E-04 | 1.835757865387E-06 | -1.886623801063E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.061 | mm | 0.116 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.729 | mm | 0.174366 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 66.798 | mm | 0.267 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.639 | mm | 0.400788 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
