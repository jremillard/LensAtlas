# Zoom lens, 8 elements, 29 to 78 mm, f/4.1 to 10.5

- lens: US6172819B1/embodiment-1-lens-table-2
- source: US6172819B1
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78
- f_number: 4.1 to 10.5
- half_field_deg: 30 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 29 to 78 mm at f/4.1 to 10.5, with a half
field of 30 to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 30 | 7.26 | 6.818524 |
| 2 | 50 | 7 | 18.8 | 3.64 | 23.01984 |
| 3 | 78 | 10.5 | 12.4 | 1.84 | 44.706056 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.423 | 2.46 | 1.53172 / 48.9 | element 1 |
| 2 | 144 | 0.9 | air |  |
| 3 | -11.652 | 1.2 | 1.834 / 37.2 | element 2 |
| 4 | 25.647 | 0 | air |  |
| 5 | 25.647 | 3.6 | 1.48749 / 70.2 | element 3 |
| 6 | -10.788 | 0.2 | air |  |
| 7 | 38.823 | 3.6 | 1.6393 / 44.9 | element 4 |
| 8 | -6.818 | 1.2 | 1.83481 / 42.7 | element 5 |
| 9 | -12.734 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -29.73 | 1.92 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -13.423 | 1.54 | air | 11 in the patent |
| 13 | -11.785 | 1.2 | 1.83481 / 42.7 | 12 in the patent, element 7 |
| 14 | -22.643 | 2.4 | air | 13 in the patent |
| 15 | -8.58 | 1.5 | 1.83481 / 42.7 | 14 in the patent, element 8 |
| 16 | -26.041 | d16 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 9.12E-05 | 3.075E-06 | -2.39E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.83 | mm | 0.0273 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.05 | mm | 0.0922 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.68 | mm | 0.179 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
