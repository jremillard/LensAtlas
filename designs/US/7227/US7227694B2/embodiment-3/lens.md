# Camera lens, 7 elements, 23.941 mm, f/1.99

- lens: US7227694B2/embodiment-3
- source: US7227694B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.941
- f_number: 1.99
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Large aperture wide-angle lens and camera
including large aperture wide-angle lens". It has 7 elements and 4 aspheric surfaces. The focal
length is 23.941 mm at f/1.99, with a half field of 41.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.5448 | 0.71 | 1.64769 / 33.8 | element 1 |
| 2 | 9.202 | 3.259 | 1.883 / 40.8 | element 2 |
| 3 | 25.7472 | 0.1 | air |  |
| 4 | 12.6172 | 2.933 | 1.804 / 46.6 | element 3 |
| 5 | 130.8193 | 1.421 | air |  |
| 6 | infinity | 0.575 | air | stop |
| 7 | 13.288 | 1 | 1.68893 / 31.1 | element 4, asphere |
| 8 | 10.9101 | 2.159 | air | asphere |
| 9 | 80.308 | 5.915 | 1.72916 / 54.7 | element 5 |
| 10 | -11.3907 | 0.1 | air |  |
| 11 | -17.2229 | 1.579 | 1.49023 / 57.5 | element 6, asphere |
| 12 | -26.7866 | 3.227 | air | asphere |
| 13 | -10.9064 | 1 | 1.58144 / 40.7 | element 7 |
| 14 | 44800600.7662 | 10.10515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | -0.6884053 | -3.3806857E-04 | -3.9731559E-04 | -1.0724916E-04 | -1.6687845E-06 | 1.2128268E-06 | -1.0474674E-08 | 5.2279487E-10 |
| 8 | -0.8276646 | -4.1842453E-04 | -7.4527082E-05 | -1.2628946E-04 | 3.7720924E-07 | 1.873455E-06 | 2.1172242E-08 | -2.9923476E-09 |
| 11 | 0.0572428 | 5.0877706E-04 | -3.8970387E-06 | 8.9428854E-06 | 2.0407906E-07 | -1.9488064E-07 | -4.2895437E-09 | 7.5434999E-10 |
| 12 | -0.0672766 | 6.4314635E-04 | 2.162092E-05 | 3.622644E-06 | -3.9753407E-08 | -8.1436235E-08 | -1.6212998E-09 | -9.8415989E-10 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 7 | 6.1372419E-11 | 3.3590719E-12 | 3.168141E-14 | 2.9565867E-16 |
| 8 | -1.8076624E-10 | 2.3418557E-12 | 2.7475526E-14 | 2.2198238E-16 |
| 11 | 1.3083557E-10 | 2.0605802E-12 | 8.3937672E-15 | -5.5629501E-16 |
| 12 | 9.4126126E-11 | 4.1782545E-12 | 1.203134E-13 | 3.0664456E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.941 | mm | 0.0958 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
