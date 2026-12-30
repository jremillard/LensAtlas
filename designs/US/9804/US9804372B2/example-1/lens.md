# Camera lens, 9 elements, 27.6 mm, f/3.6

- lens: US9804372B2/example-1
- source: US9804372B2
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.6
- f_number: 3.6
- half_field_deg: 26.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 27.6 mm at
f/3.6, with a half field of 26.33 degrees.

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
- Half field: 26.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.258 | 0.7 | 1.55332 / 71.7 | element 1 |
| 2 | 7.383 | 2.63 | air | asphere |
| 3 | -798.928 | 1.05 | 1.85478 / 24.8 | element 2 |
| 4 | -38.938 | 2.33 | air |  |
| 5 | -20.37 | 0.6 | 1.7725 / 49.6 | element 3 |
| 6 | -33.581 | 3.54 | air |  |
| 7 | infinity | 5.66 | air | stop |
| 8 | 28.548 | 2.56 | 1.51823 / 58.9 | element 4 |
| 9 | -30.856 | 3.41 | air |  |
| 10 | -33.879 | 0.7 | 1.85478 / 24.8 | element 5 |
| 11 | 71.106 | 2.22 | 1.497 / 81.5 | element 6 |
| 12 | -29.956 | 0.15 | air |  |
| 13 | 34.879 | 3.36 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -14.663 | 1.21 | air | asphere |
| 15 | 91.971 | 1.04 | 1.92286 / 18.9 | element 8 |
| 16 | -698.423 | 0.7 | 1.6968 / 55.5 | element 9 |
| 17 | 16.49 | 39.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.270572 | -3.02643E-05 | -1.33281E-07 | -4.86336E-08 | 7.53127E-10 |
| 13 | 4.50041 | -4.63832E-05 | -1.90088E-07 | 3.2956E-09 | -2.10425E-11 |
| 14 | 0.0859939 | 7.73534E-05 | -1.80446E-07 | 4.46746E-09 | -2.19319E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.6 | mm | 0.11 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.32 | mm | 0.157 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints spaces for -0.5x and -1.0x. With them the image distances come out as
  printed only for a parallel beam, so the printed image distances are not those of a near object.
  These positions are left out.
- Surface 17 has the star of an asphere in the table, but no aspheric data are printed for it.
