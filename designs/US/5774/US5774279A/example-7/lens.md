# Camera lens, 4 elements, 2.7 mm, f/2.8

- lens: US5774279A/example-7
- source: US5774279A
- example: Example 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 2.7 mm at f/2.8, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.255 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.663 | 1 | 1.492 / 57 | element 1 |
| 2 | 3.282 | 3.24 | air | asphere |
| 3 | infinity | 2 | 1.514 / 64 |  |
| 4 | infinity | 1 | 1.492 / 57 |  |
| 5 | infinity | 4.51 | air |  |
| 6 | 5.278 | 0.9 | 1.72916 / 54.7 | element 2 |
| 7 | -26.156 | 0.6 | air |  |
| 8 | 8.38 | 2.4 | 1.492 / 57 | element 3, asphere |
| 9 | -2.677 | 0.9 | 1.583 / 30 | element 4 |
| 10 | -26.229 | 1 | air | asphere |
| 11 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 12 | infinity | 2.378762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.541803 | -2.31976E-03 | -1.68963E-03 | -2.09324E-04 | -2.72664E-06 | 1.96406E-06 |
| 8 | -2.34704 | -1.12696E-03 | 5.88883E-04 | -3.02865E-04 | 7.08062E-05 | -5.49401E-05 |
| 10 | -8.0636 | 2.34304E-03 | 1.06366E-03 | -6.18838E-04 | 1.54472E-04 | -1.25627E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
- For surface 2 the text has "A6 - 1.68963". The minus sign may be a misread equal sign; a check of
  the light on the axis does not decide it.
