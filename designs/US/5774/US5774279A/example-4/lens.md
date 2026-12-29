# Camera lens, 4 elements, 3.8 mm, f/2.8

- lens: US5774279A/example-4
- source: US5774279A
- example: Example 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 5 aspheric surfaces. The focal length is 3.8 mm at f/2.8, with a half field of 44.5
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
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.447 | 1.17 | 1.492 / 57 | element 1 |
| 2 | 3.314 | 11.01 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57 |  |
| 4 | infinity | 3.6 | air |  |
| 5 | 14.908 | 1.5 | 1.72916 / 54.7 | element 2, asphere |
| 6 | -11.452 | 1 | air | asphere |
| 7 | 9.066 | 3 | 1.492 / 57 | element 3, asphere |
| 8 | -3.2 | 1.2 | 1.583 / 30 | element 4 |
| 9 | 47.563 | 1 | air | asphere |
| 10 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 11 | infinity | 3.72144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.62145 | -4.0641E-04 | 2.2739E-04 | -3.5578E-06 | -7.2144E-07 | 5.4253E-08 |
| 5 | -0.0020346 | -7.0998E-04 | -1.3081E-04 | -7.8953E-06 | -1.1741E-06 | 1.4371E-07 |
| 6 | 0.0041792 | -6.1737E-04 | -1.5287E-04 | -1.9911E-05 | 3.0156E-06 | -1.6189E-07 |
| 7 | -2.3307 | 1.0641E-03 | -1.7249E-04 | 1.1845E-05 | 7.6619E-07 | 1.7202E-08 |
| 9 | -8.0635 | 5.8566E-04 | 2.2153E-05 | -2.7496E-05 | 5.1637E-06 | -2.8897E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
