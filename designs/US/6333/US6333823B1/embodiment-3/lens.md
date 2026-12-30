# Zoom lens for a digital camera, 9 elements, 7.5 to 21.2 mm, f/2.8 to 4.8

- lens: US6333823B1/embodiment-3
- source: US6333823B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21.2
- f_number: 2.8 to 4.8
- half_field_deg: 33 to 12.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax for a digital camera with a small sensor. The front and the last group stand
still, the groups between them move. 9 elements, 1 aspheric surface, and a glass plate in front of
the sensor.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.8 | 33 | 2 | 21.973 | 9.896 | 6.232 | 0.0022 |
| 2 | 20.88 | 4.8 | 12.5 | 12.665 | 11.308 | 1.209 | 14.919 | 0.0051 |
| 3 | 21.2 | 4.8 | 12.3 | 12.66 | 11.313 | 0.952 | 15.176 | 0.005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.275 | 5.388 | 1.48749 / 70.2 | element 1 |
| 2 | 414.22 | d2 | air |  |
| 3 | 29.368 | 1.4 | 1.83400 / 37.2 | element 2 |
| 4 | 7.469 | 4.364 | air |  |
| 5 | -30.929 | 1.3 | 1.80400 / 46.6 | element 3 |
| 6 | 21.539 | 0.663 | air |  |
| 7 | 15.481 | 3.2 | 1.80518 / 25.4 | element 4 |
| 8 | -187.627 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.08 | 2.773 | 1.49700 / 81.6 | element 5 |
| 11 | 825.601 | 0.1 | air |  |
| 12 | 10.006 | 2.527 | 1.48749 / 70.2 | element 6 |
| 13 | 229.6 | 1.2 | 1.84666 / 23.8 | element 7 |
| 14 | 18.788 | 1.893 | air |  |
| 15 | 18 | 1.3 | 1.66910 / 55.4 | element 8, asphere |
| 16 | 10.879 | d16 | air |  |
| 17 | -40.629 | 2 | 1.67270 / 32.1 | element 9 |
| 18 | -20.908 | 4.999 | air |  |
| 19 | infinity | 3.79 | 1.51633 / 64.1 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -5.924E-04 | -8.105E-06 | -1.539E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 20.88 | mm | 0.0835 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 21.2 | mm | 0.0848 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has no number in the printed table. It is surface 9 here, so all later surfaces have one
  number more than in the patent.
- The back face of the last plate is the image plane, within 0.01 mm.
- The patent does not print the distance of the image. The last thickness is calculated: 0.002,
  0.005, 0.005 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
