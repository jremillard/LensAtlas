# Wide-angle lens, 6 elements, 21.15 mm, f/2.85

- lens: US5805359A/example-7
- source: US5805359A
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.15
- f_number: 2.85
- half_field_deg: 45.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 6
elements and 3 aspheric surfaces. The focal length is 21.15 mm at f/2.85, with a half field of 45.81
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
- Half field: 45.811 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9601 | 2 | 1.6516 / 58.52 | element 1, asphere |
| 2 | 11.8035 | 18.104 | air |  |
| 3 | 21.5082 | 2.824 | 1.7859 / 44.19 | element 2 |
| 4 | -34.1116 | 0.8 | 1.58267 / 46.33 | element 3 |
| 5 | -413.1548 | 1.063 | air |  |
| 6 | infinity | 1.271 | air | stop |
| 7 | -31.4484 | 2.2 | 1.72151 / 29.24 | element 4 |
| 8 | 13.9583 | 3.058 | 1.755 / 52.33 | element 5 |
| 9 | -20.9744 | 15.141 | air | asphere |
| 10 | -10.1789 | 1.65 | 1.48749 / 70.21 | element 6 |
| 11 | -16.2012 | 7.069336 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.6299E-06 | -1.4684E-08 | -6.4865E-11 | 1.8261E-13 |
| 9 | 0 | 3.2302E-05 | 8.478E-07 | -2.7757E-08 | 3.334E-10 |
| 11 | 0 | 6.4096E-05 | -2.5094E-07 | 1.1385E-09 | 9.2702E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.15 | mm | 0.0846 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
