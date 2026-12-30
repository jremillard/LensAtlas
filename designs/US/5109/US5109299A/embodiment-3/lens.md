# Zoom lens, 7 elements, 41.425 to 77.191 mm, f/3.552 to 6.619

- lens: US5109299A/embodiment-3
- source: US5109299A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.425 to 77.191
- f_number: 3.552 to 6.619
- half_field_deg: 27.574 to 15.656
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras, a positive front group and a negative rear group. Two
lenses are plastic, one of them with an aspheric surface. It has seven elements. The focal length is
41.42 to 77.19 mm at f/3.55 to f/6.62.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 41.425 | 3.552 | 27.574 | 15.072 | 7.533 |
| 2 | 55.107 | not given | not given | 8.603 | 21.818 |
| 3 | 77.191 | 6.619 | 15.656 | 3 | 44.874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6545 | 3.0988 | 1.6968 / 56.49 | element 1 |
| 2 | 477.6797 | 1.4515 | air |  |
| 3 | -23.4282 | 1.0613 | 1.834 / 37.16 | element 2 |
| 4 | 38.3809 | 3.8404 | air |  |
| 5 | -150.0055 | 2.4903 | 1.50137 / 56.4 | element 3 |
| 6 | -16.3299 | 0.15 | air |  |
| 7 | 56.2737 | 3 | 1.6583 / 53.44 | element 4 |
| 8 | -59.1896 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -67.9217 | 2.8 | 1.5005 / 56.68 | element 5 |
| 11 | -21.1147 | 0.22 | air | asphere |
| 12 | -36.7614 | 1.2 | 1.5005 / 56.68 | element 6 |
| 13 | 161.1736 | 5.9516 | air |  |
| 14 | -12.8637 | 1.6 | 1.7725 / 49.66 | element 7 |
| 15 | -26.49 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.7451E-05 | 4.4891E-08 | -1.2213E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.425 | mm | 0.166 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.533 | mm | 0.12 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55.107 | mm | 0.22 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.818 | mm | 0.12 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.191 | mm | 0.309 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.874 | mm | 0.12 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms B, C, D are those of the powers 4, 6, 8; K = 1 in the patent means a sphere here (K
  = 0).
- The patent prints 2w = 148.688 to 124.852 degrees. These are 180 degrees minus the field, in
  reversed order: 55.15 degrees at the short and 31.31 degrees at the long end, which fits 35 mm
  film.
- The table was read by an AI from the text of the patent and traced before it was taken.
