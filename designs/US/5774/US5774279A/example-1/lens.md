# Camera lens, 4 elements, 4.4 mm, f/2.8

- lens: US5774279A/example-1
- source: US5774279A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.8
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 4.4 mm at f/2.8, with a half field of 40.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.8 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.473 | 1.17 | 1.492 / 57 | element 1 |
| 2 | 3.337 | 8.42 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57 |  |
| 4 | infinity | 3.6 | air |  |
| 5 | 14.526 | 1.5 | 1.72916 / 54.7 | element 2 |
| 6 | -10.93 | 1 | air |  |
| 7 | 10 | 3 | 1.492 / 57 | element 3, asphere |
| 8 | -3.2 | 1.2 | 1.583 / 30 | element 4 |
| 9 | 200 | 1 | air | asphere |
| 10 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 11 | infinity | 3.806299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.537 | 3.842E-04 | 1.9894E-04 | -3.994E-06 | -5.5331E-07 | 8.6849E-08 |
| 7 | -2.347 | 4.072E-04 | -2.0387E-07 | -6.1365E-06 | 2.4965E-06 | -1.3595E-07 |
| 9 | -8.0636 | -2.4983E-04 | 3.1886E-05 | -1.7697E-05 | 3.2666E-06 | -1.9698E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
