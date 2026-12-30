# Zoom lens for a video camera, 8 elements, 9 to 54 mm, f/1.6

- lens: US4995707A/embodiment-3
- source: US4995707A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 1.6
- half_field_deg: 25 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a video camera, with a picture height of 4.2 mm. 8 elements, 4 aspheric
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
| 1 | 9 | 1.6 | 25 | 3 | 7.266 | 33.059 | 22.5374 |
| 2 | 22 | 1.6 | not given | 25.036 | 8.857 | 9.433 | 22.5371 |
| 3 | 54 | 1.6 | 4.45 | 38.414 | 4.229 | 0.682 | 22.5374 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.9673 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 56.1581 | 8.4998 | 1.60311 / 60.70 | element 2 |
| 3 | -206.9799 | 0.0977 | air |  |
| 4 | 40.1616 | 4.7997 | 1.70154 / 41.24 | element 3 |
| 5 | 125.0393 | d5 | air |  |
| 6 | -20.8817 | 0.9985 | 1.88300 / 40.78 | element 4 |
| 7 | 16.3829 | d7 | air | asphere |
| 8 | -38.7876 | 1.5015 | 1.84666 / 23.78 | element 5, asphere |
| 9 | -18.1358 | d9 | air |  |
| 10 | infinity | 0.3367 | air | stop |
| 11 | 23.8418 | 2.2628 | 1.74950 / 35.27 | element 6 |
| 12 | 276.6017 | 3.6459 | air |  |
| 13 | -12.9267 | 1.0011 | 1.84666 / 23.78 | element 7 |
| 14 | -117.0323 | 0.5699 | air | asphere |
| 15 | 20.4595 | 5.4 | 1.60311 / 60.70 | element 8 |
| 16 | -11.4005 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3166E-04 | 1.0206E-06 | 1.2415E-08 | 0 | 0 |
| 8 | 0 | -5.4128E-06 | 3.9408E-07 | -4.1593E-09 | 0 | 0 |
| 14 | 0 | 0 | 0 | -5.8492E-09 | -7.8526E-11 | 1.412E-14 |
| 16 | 0 | 1.8651E-04 | -2.5411E-07 | 1.3602E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The outermost rays at the longest focal length miss by 0.8 mm at f/1.6; at 70 percent of the
  aperture the blur is 0.003 mm. The front lens may cut them off, or a small aspheric term is
  misprinted; no change was made.
- The patent does not print the distance of the image. The last thickness is calculated: 22.537,
  22.537, 22.537 mm at the 3 positions. It stays the same, which supports the table.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
