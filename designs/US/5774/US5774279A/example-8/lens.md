# Camera lens, 4 elements, 3.2 mm, f/2.8

- lens: US5774279A/example-8
- source: US5774279A
- example: Example 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 3.2 mm at f/2.8, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.3 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.534 | 1 | 1.492 / 57 | element 1 |
| 2 | 2.328 | 5 | air | asphere |
| 3 | infinity | 2 | 1.514 / 73 |  |
| 4 | infinity | 1 | 1.492 / 57 |  |
| 5 | infinity | 4.6 | air |  |
| 6 | 5.907 | 1.6 | 1.48749 / 70.2 | element 2 |
| 7 | -5.907 | 0.5 | air |  |
| 8 | 12.079 | 2.5 | 1.492 / 57 | element 3, asphere |
| 9 | -2.534 | 1 | 1.583 / 30 | element 4 |
| 10 | -492.074 | 1 | air | asphere |
| 11 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 12 | infinity | 3.31166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.357083 | -2.4232E-03 | 1.10836E-03 | -1.90613E-04 | 1.22244E-05 |
| 8 | -12.0921 | -2.1604E-03 | -2.6399E-04 | -8.87188E-06 | 4.5663E-06 |
| 10 | -8730320 | -3.93597E-03 | -2.37686E-04 | 3.05305E-05 | -1.60686E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
