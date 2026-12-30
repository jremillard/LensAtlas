# Zoom lens, 4 elements, 2 to 4 mm, f/2.8 to 4.3

- lens: US7016119B2/embodiment-1
- source: US7016119B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2 to 4
- f_number: 2.8 to 4.3
- half_field_deg: 18.55 to 9.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 4 elements and 5
aspheric surfaces. The focal length is 2 to 4 mm at f/2.8 to 4.3, with a half field of 18.55 to 9.45
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 2 | 2.8 | 18.55 | 1.88 | 0.3 | 0.3598663 |
| 2 | 4 | 4.3 | 9.45 | 0.42 | 1.71 | 0.3631073 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.462 | 0.7 | 1.48749 / 70.2 | element 1 |
| 2 | 1.609 | d2 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | 0.94 | 1.04 | 1.48749 / 70.2 | element 2, asphere |
| 5 | -11.244 | 0.16 | air | asphere |
| 6 | 12.746 | 0.7 | 1.62004 / 36.3 | element 3 |
| 7 | 2.374 | d7 | air |  |
| 8 | 19.388 | 0.96 | 1.49176 / 57.4 | element 4, asphere |
| 9 | -3.845 | 0.2 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.1 | filter |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.9022E-03 | 0 | 0 |
| 4 | 0 | -4.6124E-02 | 1.8269E-01 | -3.4874E-01 |
| 5 | 0 | 3.4242E-01 | 0 | 6.1481E-01 |
| 8 | 0 | -1.9727E-02 | 1.2566E-02 | 0 |
| 9 | 0 | -1.7928E-02 | 7.9744E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2 | mm | 0.02 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4 | mm | 0.02 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.36 | mm | 0.02 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.36 | mm | 0.02 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm 0.20 mm in front of the second group. It is entered as a surface of
  its own, so surface numbers from 3 on are one higher than in the patent, and the space d2 is 0.20
  mm shorter.
- The table prints a second aspheric coefficient for surface 4 of the patent (5 here) under A6. Used
  here: it is A8. With A6 the light on the axis is spread 5 to 20 times wider, in all three
  embodiments and at both zoom positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
