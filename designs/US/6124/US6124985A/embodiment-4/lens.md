# Zoom eyepiece, 8 elements, 60.69 to 25.69 mm, f/3 to 1.4

- lens: US6124985A/embodiment-4
- source: US6124985A
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 60.69 to 25.69
- f_number: 3 to 1.4
- half_field_deg: 14.1 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 8
elements and 2 aspheric surfaces. The focal length is 60.69 to 25.69 mm at f/3 to 1.4, with a half
field of 14.1 to 15.4 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 |
|---|---|---|---|---|---|---|
| 1 | 60.69 | 3 | 14.1 | 22.87 | 2.56 | 35.612444 |
| 2 | 25.69 | 1.4 | 15.4 | 10.09 | 15.34 | 32.965625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.45 | 3.5 | 1.51633 / 64.1 | element 1 |
| 2 | -65.106 | d2 | air |  |
| 3 | -16.5 | 1.5 | 1.744 / 44.8 | element 2 |
| 4 | 84.318 | 0.9 | air |  |
| 5 | -65.806 | 1.5 | 1.49176 / 57.4 | element 3, asphere |
| 6 | 90 | d6 | air |  |
| 7 | infinity | 4 | 1.49176 / 57.4 | element 4 |
| 8 | -48.357 | 0.1 | air | asphere |
| 9 | 216.203 | 8 | 1.51633 / 64.1 | element 5 |
| 10 | -42.6 | 0.1 | air |  |
| 11 | 197.685 | 3.5 | 1.78472 / 25.7 | element 6 |
| 12 | 45 | 12.9 | 1.62041 / 60.3 | element 7 |
| 13 | -45 | 0.1 | air |  |
| 14 | 45 | 6.5 | 1.51633 / 64.1 | element 8 |
| 15 | 360 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 4.377E-05 | 2.15E-08 |
| 8 | 0 | 9.887E-06 | 4.83E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.69 | mm | 0.243 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.61 | mm | 0.142 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 25.69 | mm | 0.103 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.97 | mm | 0.132 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is a zoom magnifier. The table runs from the eye to the object, so the eye stands in front of
  surface 1 and the object lies at the image plane of the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
