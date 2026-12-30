# Zoom lens for a video camera, 8 elements, 8 to 48 mm, f/2.8

- lens: US4995707A/embodiment-2
- source: US4995707A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 48
- f_number: 2.8
- half_field_deg: 27.7 to 5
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
| 1 | 8 | 2.8 | 27.7 | 2.995 | 4.729 | 32.896 | 20.8672 |
| 2 | 19.6 | 2.8 | not given | 20.373 | 14.159 | 6.087 | 20.8685 |
| 3 | 48 | 2.8 | 5 | 30.568 | 4.611 | 5.44 | 20.8687 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.2922 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 39.5555 | 8.4705 | 1.60311 / 60.70 | element 2 |
| 3 | -195.7503 | 0.1298 | air |  |
| 4 | 33.861 | 4.3713 | 1.70154 / 41.24 | element 3 |
| 5 | 100.0882 | d5 | air |  |
| 6 | -24.3064 | 0.999 | 1.60311 / 60.70 | element 4 |
| 7 | 9.0958 | d7 | air | asphere |
| 8 | -35.0131 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | -24.6748 | d9 | air |  |
| 10 | infinity | 3.1766 | air | stop |
| 11 | 22.4068 | 4.0113 | 1.74950 / 35.27 | element 6 |
| 12 | 159.7938 | 9.3162 | air |  |
| 13 | -11.7175 | 0.705 | 1.84666 / 23.78 | element 7 |
| 14 | -86.7995 | 0.5702 | air |  |
| 15 | 19.5096 | 3.9003 | 1.60311 / 60.70 | element 8 |
| 16 | -9.852 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.7679E-04 | -1.8251E-07 | -3.3198E-08 |
| 16 | 0 | 2.4571E-04 | 1.3684E-06 | -1.2825E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out d8, the thickness of element 5 (surface 8). It is 1.5: with it the three
  printed focal lengths follow (8.000, 19.602, 48.004 mm) and the image stays in one place within
  0.002 mm. Embodiments 1 and 3 have 1.5019 and 1.5015 there.
- The patent does not print the distance of the image. The last thickness is calculated: 20.867,
  20.869, 20.869 mm at the 3 positions. It stays the same, which supports the table.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
