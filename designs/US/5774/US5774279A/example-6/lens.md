# Camera lens, 6 elements, 4.4 mm, f/2.8

- lens: US5774279A/example-6
- source: US5774279A
- example: Example 6, in text.md
- type: camera lens
- elements: 6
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

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 6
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
- Stop: 1.8 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.38 | 1.2 | 1.492 / 57 | element 1 |
| 2 | 4.91 | 1.8 | air | asphere |
| 3 | 17.99 | 1.2 | 1.492 / 57 | element 2 |
| 4 | 5.629 | 5.84 | air |  |
| 5 | infinity | 1 | 1.492 / 57 |  |
| 6 | infinity | 3.6 | air |  |
| 7 | 7.085 | 1.5 | 1.48749 / 70.2 | element 3 |
| 8 | -12.843 | 0.5 | air |  |
| 9 | 5.536 | 3.2 | 1.492 / 57 | element 4, asphere |
| 10 | -3.5 | 1.2 | 1.583 / 30 | element 5 |
| 11 | -112.655 | 0.5 | air | asphere |
| 12 | -10.056 | 1.2 | 1.583 / 30 | element 6 |
| 13 | 169.353 | 1 | air |  |
| 14 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.956056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.3836 | 1.108E-04 | 1.6083E-04 | -1.4029E-05 | 8.1696E-07 | -1.1399E-08 |
| 9 | -2.2946 | 1.957E-03 | 2.3176E-04 | -6.8738E-05 | 1.0383E-05 | -5.1624E-07 |
| 11 | -8.0647 | 3.085E-03 | 2.7271E-04 | -1.2997E-05 | -1.2639E-06 | 3.93E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
