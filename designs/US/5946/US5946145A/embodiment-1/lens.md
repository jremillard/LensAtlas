# Zoom lens, 11 elements, 38.81 to 183.37 mm, f/3.88 to 11

- lens: US5946145A/embodiment-1
- source: US5946145A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.81 to 183.37
- f_number: 3.88 to 11
- half_field_deg: 29.44 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and one aspheric surface. The focal length is 38.81 to 183.37 mm at f/3.88 to 11, with a half
field of 29.44 to 6.6 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.81 | 3.88 | 29.44 | 1.507 | 2.929 | 4.6059 | 19.9499 | 7.927123 |
| 2 | 75.35 | 6.13 | 15.51 | 13.7188 | 4.2541 | 3.2808 | 11.5156 | 28.752808 |
| 3 | 125.59 | 8.54 | 9.51 | 22.8284 | 5.3555 | 2.1794 | 6.7485 | 52.137893 |
| 4 | 183.37 | 11 | 6.6 | 28.1015 | 6.2791 | 1.2558 | 3.893 | 76.462165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.4846 | 4.27 | 1.48749 / 70.45 | element 1 |
| 2 | -37.9065 | 1.381 | 1.84666 / 23.83 | element 2 |
| 3 | -62.8064 | d3 | air |  |
| 4 | -38.7725 | 1 | 1.835 / 42.97 | element 3 |
| 5 | 25.8577 | 1 | air |  |
| 6 | 21.8269 | 3.767 | 1.76182 / 26.55 | element 4 |
| 7 | -50.9382 | d7 | air |  |
| 8 | -21.0028 | 1 | 1.8042 / 46.51 | element 5 |
| 9 | 305.688 | d9 | air |  |
| 10 | infinity | 1.758 | air | stop |
| 11 | 59.6582 | 2.512 | 1.5145 / 63.05 | element 6 |
| 12 | -24.2827 | 1.381 | air | asphere |
| 13 | 44.8563 | 3.767 | 1.48749 / 70.45 | element 7 |
| 14 | -14.7566 | 1 | 1.84666 / 23.83 | element 8 |
| 15 | -23.6485 | d15 | air |  |
| 16 | -409.2955 | 3.391 | 1.7552 / 27.53 | element 9 |
| 17 | -30.3185 | 0.984 | air |  |
| 18 | -84.3775 | 1.256 | 1.835 / 42.97 | element 10 |
| 19 | 88.838 | 5.729 | air |  |
| 20 | -15.2948 | 1.507 | 1.8042 / 46.51 | element 11 |
| 21 | -84.9742 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 1.41918E-05 | -3.06586E-08 | 5.44479E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.81 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.912 | mm | 0.0316 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 75.35 | mm | 0.301 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.7151 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 125.59 | mm | 0.502 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.0648 | mm | 0.208 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 183.37 | mm | 0.733 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 76.3388 | mm | 0.305 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field: the patent prints "2 omega = 29.44 to 6.6", but these are half angles, as in embodiments
  2 and 4: they give the half diagonal of 35 mm film at all positions.
