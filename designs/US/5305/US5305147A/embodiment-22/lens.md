# Eyepiece, 4 elements, 1 mm, f/1.99

- lens: US5305147A/embodiment-22
- source: US5305147A
- example: Embodiment 22, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 54.4863 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.0983.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1092 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0328 | air |  |
| 3 | infinity | 0.0546 | air | stop |
| 4 | 0.5458 | 0.2566 | 1.83481 / 42.72 | element 1 |
| 5 | 1.2445 | 0.1172 | air |  |
| 6 | -3.5415 | 0.2511 | 1.78472 / 25.71 | element 2 |
| 7 | 0.4498 | 0.2346 | air | asphere |
| 8 | 0.5075 | 0.0601 | 1.5927 / 35.29 | element 3, asphere |
| 9 | 0.3057 | 0.3166 | 1.7725 / 49.66 | element 4 |
| 10 | -2.758 | 0.2293 | air |  |
| 11 | infinity | 0.1092 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.109265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.0378E+00 | -1.1594E+02 | 6.5714E+03 | -1.0869E+05 |
| 8 | 0 | -1.9306E+00 | -2.7782E+01 | 8.6751E+02 | -1.1425E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the fiber bundle; the printed object distance is on the eye side.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
