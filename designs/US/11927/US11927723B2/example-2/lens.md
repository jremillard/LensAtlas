# Wide-angle lens, 7 elements, 10.19 mm, f/2.88

- lens: US11927723B2/example-2
- source: US11927723B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.19
- f_number: 2.88
- half_field_deg: 73.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 6 aspheric surfaces. The focal
length is 10.19 mm at f/2.88, with a half field of 73.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.211 | 2.5 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 22.019 | 8.09 | air | asphere |
| 3 | -184.149 | 3 | 1.6727 / 32.1 | element 2 |
| 4 | 6.662 | 9.47 | air |  |
| 5 | 73.659 | 1.03 | 1.8707 / 40.7 | element 3 |
| 6 | -15.158 | 4.34 | air |  |
| 7 | infinity | 3.1 | air | stop |
| 8 | 14.557 | 1.41 | 1.497 / 81.5 | element 4 |
| 9 | -15.016 | 4.19 | air |  |
| 10 | -6.284 | 0.46 | 1.95906 / 17.5 | element 5 |
| 11 | -28.261 | 1.19 | air |  |
| 12 | 111.969 | 2.81 | 1.5316 / 55.8 | element 6, asphere |
| 13 | -6.079 | 0.1 | air | asphere |
| 14 | 60.016 | 4 | 1.5316 / 55.8 | element 7, asphere |
| 15 | 788.576 | 2.38 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.94983E-05 | -7.98981E-07 | 0 |
| 2 | 0 | 1.87777E-04 | -1.69133E-06 | 1.57584E-08 |
| 12 | 507.374 | -1.43699E-03 | 1.18112E-05 | 0 |
| 13 | 0 | -1.87271E-04 | 2.43586E-05 | 0 |
| 14 | 0 | 6.77818E-05 | 8.73334E-06 | 0 |
| 15 | 0 | -2.43181E-03 | 3.81106E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.19 | mm | 0.0408 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.04 | mm | 0.0162 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 27 degrees as paraxial and 73.85 degrees as actual half angle. The image
  height is 5.20.
