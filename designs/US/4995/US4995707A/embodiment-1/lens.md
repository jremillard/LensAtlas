# Zoom lens for a video camera, 8 elements, 9 to 54 mm, f/1.9

- lens: US4995707A/embodiment-1
- source: US4995707A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 1.9
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a video camera, with a picture height of 4.2 mm. 8 elements, 2 aspheric
surfaces. The parts in front of the stop move, the group behind it stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 1.9 | 25 | 3.001 | 10.045 | 25.288 | 17.5607 |
| 2 | 22 | 1.9 | not given | 19.691 | 12.39 | 6.254 | 17.5605 |
| 3 | 54 | 1.9 | 4.45 | 29.019 | 5.002 | 4.313 | 17.5607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.6412 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 38.445 | 9.0001 | 1.56965 / 49.33 | element 2 |
| 3 | -116.1673 | 0.1459 | air |  |
| 4 | 26.3029 | 4.0005 | 1.69350 / 53.23 | element 3 |
| 5 | 47.5098 | d5 | air |  |
| 6 | -24.6181 | 0.6877 | 1.88300 / 40.78 | element 4 |
| 7 | 12.6521 | d7 | air | asphere |
| 8 | -35.2648 | 1.5019 | 1.84666 / 23.78 | element 5 |
| 9 | -20.6254 | d9 | air |  |
| 10 | infinity | 3.3014 | air | stop |
| 11 | 10.6915 | 6.9998 | 1.74950 / 35.27 | element 6 |
| 12 | -54.3358 | 0.2953 | air |  |
| 13 | -40.2653 | 0.5002 | 1.84666 / 23.78 | element 7 |
| 14 | 9.1909 | 0.3188 | air |  |
| 15 | 9.8937 | 2.2 | 1.60311 / 60.70 | element 8 |
| 16 | -33.6823 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.9549E-04 | 2.6729E-06 | -4.4438E-08 |
| 16 | 0 | 2.9143E-04 | -1.6685E-06 | 7.6109E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated: 17.561,
  17.560, 17.561 mm at the 3 positions. It stays the same, which supports the table.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
