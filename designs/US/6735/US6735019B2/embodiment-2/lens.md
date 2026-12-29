# Eyepiece, 5 elements, 20 to 10.15 mm

- lens: US6735019B2/embodiment-2
- source: US6735019B2
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20 to 10.15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by PENTAX Corporation from the patent "Zoom eyepiece optical system". It has 5 elements
and one aspheric surface. The focal length is 20 to 10.15 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -38.26 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- No image: the light leaves at -1 diopter, as if from a point 1 m in front of the eye. The last
  thickness is the distance to the eye.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | not given | not given | 12.75 | 11.31 | 13.9 | 14 |
| 2 | 13.23 | not given | not given | 8.56 | 21.83 | 7.58 | 12 |
| 3 | 10.15 | not given | not given | 6.58 | 29.21 | 2.18 | 12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.17 | 11.25 | 1.51633 / 64.1 | element 1 |
| 2 | 15.336 | d2 | air |  |
| 3 | -28.452 | 3.07 | 1.51633 / 64.1 | element 2 |
| 4 | 21.343 | d4 | air |  |
| 5 | 19.781 | 8.36 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -23.004 | d6 | air |  |
| 7 | 16.218 | 8.31 | 1.51633 / 64.1 | element 4 |
| 8 | -13.202 | 1.92 | 1.78472 / 25.7 | element 5 |
| 9 | -42.941 | d9 | air | to the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -5.8304E-05 | 2.0668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.23 | mm | 0.0529 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10.15 | mm | 0.0406 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Eyepiece. The patent prints an object distance of 38.26. The light leaves at the printed -1
  diopter only if this point, the image of the objective, lies behind surface 1. So the object
  distance is negative here.
