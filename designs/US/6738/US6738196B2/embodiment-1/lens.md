# Projection lens, 15 elements, 1 mm

- lens: US6738196B2/embodiment-1
- source: US6738196B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens with distortion
correction and projection optical apparatus using it". It has 15 elements and 2 aspheric surfaces.
The focal length is 1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d18 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.4192 | 0.5936 | 0.1361 | 0.1862 | 0.493472 |
| 2 | not given | not given | not given | 0.3078 | 0.4737 | 0.3397 | 0.2139 | 0.493465 |
| 3 | not given | not given | not given | 0.2154 | 0.4223 | 0.5364 | 0.161 | 0.493585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6767 | 0.0844 | 1.5168 / 64.2 | element 1 |
| 2 | 1.0013 | 0.1568 | air |  |
| 3 | 1.6662 | 0.0708 | 1.7725 / 49.6 | element 2 |
| 4 | 1.0216 | 0.0041 | 1.52771 / 41.8 | element 3 |
| 5 | 0.9424 | 0.4577 | air | asphere |
| 6 | -1.4984 | 0.0626 | 1.48749 / 70.2 | element 4 |
| 7 | 3.3574 | d7 | air |  |
| 8 | 3.9898 | 0.2535 | 1.804 / 46.6 | element 5 |
| 9 | -3.0397 | 0.0238 | air |  |
| 10 | 2.3513 | 0.3457 | 1.8061 / 40.9 | element 6 |
| 11 | -1.8866 | 0.0654 | 1.84667 / 23.8 | element 7 |
| 12 | -15.3563 | 0.5174 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 4.9818 | 0.1416 | 1.7725 / 49.6 | element 8 |
| 15 | -0.785 | 0.0436 | 1.83481 / 42.7 | element 9 |
| 16 | -2.7325 | d16 | air |  |
| 17 | -1.2701 | 0.0409 | 1.51742 / 52.4 | element 10 |
| 18 | 3.7928 | d18 | air |  |
| 19 | -1.1501 | 0.0517 | 1.84667 / 23.8 | element 11 |
| 20 | 1.5472 | 0.2631 | 1.5168 / 64.2 | element 12 |
| 21 | -1.5472 | 0.0363 | air |  |
| 22 | 4.7966 | 0.3044 | 1.79952 / 42.2 | element 13 |
| 23 | -1.54 | 0.0312 | air |  |
| 24 | 2.4375 | 0.0055 | 1.52771 / 41.8 | element 14, asphere |
| 25 | 2.7045 | 0.224 | 1.7725 / 49.6 | element 15 |
| 26 | -8.4942 | 0.0272 | air |  |
| 27 | infinity | 0.8719 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.6064 | 1.114E-02 | -2.484E-02 | 6.156E-02 | -3.166E-02 |
| 24 | 0.001 | -4.633E-02 | 1.538E-02 | -2.412E-02 | 5.244E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the spaces at the middle and telephoto positions, but not the focal lengths
  there.
