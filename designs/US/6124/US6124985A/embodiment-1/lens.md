# Zoom eyepiece, 7 elements, 60.57 to 25.69 mm, f/3 to 1.4

- lens: US6124985A/embodiment-1
- source: US6124985A
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 60.57 to 25.69
- f_number: 3 to 1.4
- half_field_deg: 15.4 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 7
elements and 3 aspheric surfaces. The focal length is 60.57 to 25.69 mm at f/3 to 1.4, with a half
field of 15.4 to 16.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 60.57 | 3 | 15.4 | 20.9 | 2.37 | 37.238175 |
| 2 | 25.69 | 1.4 | 16.3 | 9.5 | 13.76 | 33.503312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | -176.08 | d2 | air |  |
| 3 | -17.279 | 1.5 | 1.744 / 44.8 | element 2 |
| 4 | 43 | 1.6 | air |  |
| 5 | -48.425 | 1.5 | 1.49176 / 57.4 | element 3, asphere |
| 6 | 143.44 | d6 | air |  |
| 7 | 133.832 | 10 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -26 | 0.2 | air | asphere |
| 9 | 197.685 | 3.5 | 1.78472 / 25.7 | element 5 |
| 10 | 45 | 12.9 | 1.62041 / 60.3 | element 6 |
| 11 | -45 | 0.2 | air |  |
| 12 | 44.03 | 9.5 | 1.51633 / 64.1 | element 7 |
| 13 | -712.969 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 6.63E-05 | 0 |
| 7 | 0 | -6.32E-06 | 0 |
| 8 | 0 | 5.45E-06 | 3.68E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.57 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.25 | mm | 0.149 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.69 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.5 | mm | 0.134 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is a zoom magnifier. The table runs from the eye to the object, so the eye stands in front of
  surface 1 and the object lies at the image plane of the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
