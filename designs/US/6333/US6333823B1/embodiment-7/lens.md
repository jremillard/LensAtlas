# Zoom lens for a digital camera, 10 elements, 8.35 to 23.6 mm, f/2.8 to 4.6

- lens: US6333823B1/embodiment-7
- source: US6333823B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.35 to 23.6
- f_number: 2.8 to 4.6
- half_field_deg: 30.3 to 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax for a digital camera with a small sensor. The front and the last group stand
still, the groups between them move. 10 elements, 1 aspheric surface, and a glass plate in front of
the sensor.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.35 | 2.8 | 30.3 | 2 | 12.232 | 9.531 | 4.999 | 0.0019 |
| 2 | 14.5 | 3.4 | 17.8 | 9.631 | 4.601 | 6.284 | 8.246 | 0.0027 |
| 3 | 23.6 | 4.6 | 11.1 | 12.724 | 1.508 | 0.971 | 13.558 | 0.0051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.193 | 5.022 | 1.48749 / 70.2 | element 1 |
| 2 | 198.129 | d2 | air |  |
| 3 | 27.829 | 1.4 | 1.83400 / 37.2 | element 2 |
| 4 | 7.414 | 4.134 | air |  |
| 5 | -43.539 | 1.3 | 1.78800 / 47.4 | element 3 |
| 6 | 16.76 | 0.37 | air |  |
| 7 | 13.247 | 3.2 | 1.80518 / 25.4 | element 4 |
| 8 | 365.546 | d8 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 | prism, front face |
| 10 | infinity | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.457 | 2.973 | 1.48749 / 70.2 | element 6 |
| 13 | -65.344 | 0.102 | air |  |
| 14 | 9.746 | 2.661 | 1.48749 / 70.2 | element 7 |
| 15 | -811.908 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 17.006 | 1.464 | air |  |
| 17 | 25 | 1.3 | 1.66910 / 55.4 | element 9, asphere |
| 18 | 12.326 | 7.321 | air |  |
| 19 | 54.145 | 2 | 1.80518 / 25.4 | element 10 |
| 20 | -323.292 | d20 | air |  |
| 21 | infinity | 3.79 | 1.51633 / 64.1 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -5.272E-04 | -6.482E-06 | -1.058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.35 | mm | 0.0334 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has no number in the printed table. It is surface 11 here, so all later surfaces have one
  number more than in the patent.
- The back face of the last plate is the image plane, within 0.01 mm.
- The patent prints -0.6482E-6 for A6 and 0.1058E-6 for A8 of the aspheric surface. With them the
  outer rays miss the focus by 0.1 mm in all three positions. With -0.6482E-5 and -0.1058E-6 the
  lens is sharp to 0.002 mm, and both terms fit those of the other embodiments. Both were corrected.
- Surfaces 9 and 10 are a prism that folds the light. The table gives it as a glass block of 10 mm.
- The patent does not print the distance of the image. The last thickness is calculated: 0.002,
  0.003, 0.005 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
