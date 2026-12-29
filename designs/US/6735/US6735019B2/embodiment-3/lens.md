# Eyepiece, 7 elements, 19.98 to 7.78 mm

- lens: US6735019B2/embodiment-3
- source: US6735019B2
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 19.98 to 7.78
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by PENTAX Corporation from the patent "Zoom eyepiece optical system". It has 7 elements
and one aspheric surface. The focal length is 19.98 to 7.78 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -26.8 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- No image: the light leaves at -1 diopter, as if from a point 1 m in front of the eye. The last
  thickness is the distance to the eye.

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 19.98 | not given | not given | 10.12 | 12.89 | 23.79 | 8 |
| 2 | 12.42 | not given | not given | 6.72 | 25.3 | 14.78 | 8 |
| 3 | 7.78 | not given | not given | 4.6 | 41 | 1.2 | 15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.852 | 3.8 | 1.49176 / 57.4 | element 1 |
| 2 | -45.871 | d2 | air | asphere |
| 3 | -14.159 | 3.54 | 1.85026 / 32.3 | element 2 |
| 4 | -9.482 | 1.65 | 1.51454 / 54.7 | element 3 |
| 5 | 15.17 | d5 | air |  |
| 6 | -767.478 | 2 | 1.84666 / 23.8 | element 4 |
| 7 | 20.227 | 12.3 | 1.72916 / 54.7 | element 5 |
| 8 | -24.412 | 0.5 | air |  |
| 9 | 37.926 | 6.2 | 1.6968 / 55.5 | element 6 |
| 10 | -126.42 | d10 | air |  |
| 11 | 22.116 | 3.16 | 1.51633 / 64.1 | element 7 |
| 12 | 39.569 | d12 | air | to the eye |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | 0 | 7.7E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.98 | mm | 0.0799 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 7.78 | mm | 0.0311 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Eyepiece. The patent prints an object distance of 26.8. The light leaves at the printed -1 diopter
  only if this point, the image of the objective, lies behind surface 1. So the object distance is
  negative here.
