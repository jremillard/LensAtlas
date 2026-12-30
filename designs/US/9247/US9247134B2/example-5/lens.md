# Camera lens, 9 elements, 23 mm, f/2.03

- lens: US9247134B2/example-5
- source: US9247134B2
- example: Example 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23
- f_number: 2.03
- half_field_deg: 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Wide-angle lens system, image sensing optical
device and digital apparatus". It has 9 elements and 2 aspheric surfaces. The focal length is 23 mm
at f/2.03, with a half field of 15.85 degrees. The table gives it focused at infinity and at 2 near
distances, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.8455 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d11 |
|---|---|---|---|
| 1 | infinity | 2.623 | 5.073 |
| 2 | 925.301 | 3.506 | 4.19 |
| 3 | 234 | 6.196 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.239 | 1.5 | 1.48749 / 70.45 | element 1 |
| 2 | 10.408 | 9.874 | air |  |
| 3 | -12.658 | 5.279 | 1.83481 / 42.72 | element 2 |
| 4 | -15.861 | 0.2 | air |  |
| 5 | 32.372 | 0.8 | 1.84666 / 23.78 | element 3 |
| 6 | 17.568 | 4.615 | 1.83481 / 42.72 | element 4 |
| 7 | -61.4 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -291.851 | 0.8 | 1.7433 / 49.23 | element 5 |
| 10 | 14.173 | 3.043 | 1.497 / 81.61 | element 6 |
| 11 | 95.544 | d11 | air |  |
| 12 | 23.372 | 4.586 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -20.098 | 0.2 | air | asphere |
| 14 | 79.06 | 0.8 | 1.69895 / 30.05 | element 8 |
| 15 | 12.877 | 2.229 | 1.91082 / 35.25 | element 9 |
| 16 | 17.245 | 19.578 | air |  |
| 17 | infinity | 3 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.99722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.44408E-05 | -3.33996E-08 | 0 |
| 13 | 0 | 4.37817E-05 | -1.40417E-07 | 3.65864E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23 | mm | 0.092 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.99722 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 0.99722 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 11 of the patent change with the object distance. The table gives all
  printed settings.
