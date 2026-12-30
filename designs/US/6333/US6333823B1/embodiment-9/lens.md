# Zoom lens for a digital camera, 10 elements, 7.5 to 21.2 mm, f/2.8 to 5.2

- lens: US6333823B1/embodiment-9
- source: US6333823B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21.2
- f_number: 2.8 to 5.2
- half_field_deg: 33 to 12.4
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.8 | 33 | 2 | 11.263 | 11.274 | 5.962 | 0.0036 |
| 2 | 19.2 | 4.7 | 13.6 | 11.956 | 1.307 | 2.774 | 14.462 | 0.0085 |
| 3 | 21.2 | 5.2 | 12.4 | 11.763 | 1.5 | 0.992 | 16.244 | 0.0101 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.363 | 4.319 | 1.48749 / 70.2 | element 1 |
| 2 | 617.255 | d2 | air |  |
| 3 | 27.003 | 1.4 | 1.83400 / 37.2 | element 2 |
| 4 | 7.588 | 4.178 | air |  |
| 5 | -35.577 | 1.3 | 1.80400 / 46.6 | element 3 |
| 6 | 22.093 | 1.02 | air |  |
| 7 | 15.786 | 3.2 | 1.80518 / 25.4 | element 4 |
| 8 | -661.726 | d8 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 | prism, front face |
| 10 | infinity | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.546 | 2.822 | 1.49700 / 81.6 | element 6 |
| 13 | -291.107 | 0.1 | air |  |
| 14 | 9.64 | 2.45 | 1.48749 / 70.2 | element 7 |
| 15 | 101.558 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 16.271 | 1.422 | air |  |
| 17 | 21.061 | 1.3 | 1.66910 / 55.4 | element 9, asphere |
| 18 | 10.656 | d18 | air |  |
| 19 | -32.322 | 2 | 1.67270 / 32.1 | element 10 |
| 20 | -16.899 | 4.999 | air |  |
| 21 | infinity | 3.79 | 1.51633 / 64.1 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -7.2E-04 | -1.017E-05 | -2.324E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 19.2 | mm | 0.0768 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 21.2 | mm | 0.0848 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has no number in the printed table. It is surface 11 here, so all later surfaces have one
  number more than in the patent.
- The back face of the last plate is the image plane, within 0.01 mm.
- Surfaces 9 and 10 are a prism that folds the light. The table gives it as a glass block of 10 mm.
- The patent does not print the distance of the image. The last thickness is calculated: 0.004,
  0.008, 0.010 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
