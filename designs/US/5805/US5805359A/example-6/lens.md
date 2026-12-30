# Camera lens, 6 elements, 28.2 mm, f/2.88

- lens: US5805359A/example-6
- source: US5805359A
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.2
- f_number: 2.88
- half_field_deg: 37.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 6
elements and one aspheric surface. The focal length is 28.2 mm at f/2.88, with a half field of 37.46
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.462 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.5447 | 3.693 | 1.6779 / 55.33 | element 1 |
| 2 | 11.9475 | 15.687 | air |  |
| 3 | 24.4378 | 2.61 | 1.7725 / 49.6 | element 2 |
| 4 | -88.469 | 0.8 | 1.63636 / 35.37 | element 3 |
| 5 | 55.1463 | 1.163 | air |  |
| 6 | infinity | 0.85 | air | stop |
| 7 | -64133.6418 | 10.197 | 1.71736 / 29.51 | element 4 |
| 8 | 15.338 | 4.279 | 1.7725 / 49.6 | element 5 |
| 9 | -27.1236 | 16.764 | air | asphere |
| 10 | -14.2958 | 1.65 | 1.48749 / 70.21 | element 6 |
| 11 | -40.8089 | 7.378622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.971E-05 | 6.8681E-08 | -7.3357E-10 | 7.89E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.2 | mm | 0.113 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
