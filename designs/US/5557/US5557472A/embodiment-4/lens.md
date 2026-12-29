# Camera lens, 8 elements, 12.3 mm, f/0.82

- lens: US5557472A/embodiment-4
- source: US5557472A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 0.82
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and one aspheric surface. The focal length is 12.3 mm at f/0.82, with a half field
of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.625 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.42 | 6.86 | 1.834 / 37.2 | element 1 |
| 2 | 166.09 | 0.3 | air |  |
| 3 | 31.253 | 1.9 | 1.56732 / 42.8 | element 2 |
| 4 | 13.785 | 1.79 | air |  |
| 5 | 21515.462 | 2.13 | 1.51742 / 52.4 | element 3 |
| 6 | 7.087 | 4.34 | air |  |
| 7 | -5.881 | 2.51 | 1.84666 / 23.8 | element 4 |
| 8 | -7.952 | 3.25 | air |  |
| 9 | -42.846 | 1.5 | 1.84666 / 23.8 | element 5 |
| 10 | 16.143 | 7.59 | 1.741 / 52.7 | element 6 |
| 11 | -18.975 | 0.71 | air |  |
| 12 | 14.937 | 8.03 | 1.48749 / 70.2 | element 7 |
| 13 | -147.442 | 3.47 | air |  |
| 14 | 18.582 | 4.75 | 1.59015 / 61.4 | element 8, asphere |
| 15 | -37.278 | 5 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 |  |
| 17 | infinity | -0.006359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.307E-05 | -4.815E-07 | -8.4666E-10 | -3.6606E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: a diaphragm stands between the front and the rear lens group.
