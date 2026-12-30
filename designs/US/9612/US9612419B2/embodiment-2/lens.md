# Camera lens, 6 elements, 14.31 mm, f/2.45

- lens: US9612419B2/embodiment-2
- source: US9612419B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.31
- f_number: 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 6
elements and 4 aspheric surfaces. The focal length is 14.31 mm at f/2.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.231 | 1.186 | 1.42 / 95 | element 1 |
| 2 | 6.937 | 2.949 | air | asphere |
| 3 | 13.103 | 1.531 | 1.93 / 25.5 | element 2 |
| 4 | 21.037 | 3.326 | air |  |
| 5 | infinity | 2.453 | air | stop |
| 6 | -13.204 | 0.984 | 1.73 / 21.1 | element 3, asphere |
| 7 | 946.675 | 0.268 | air |  |
| 8 | 65.268 | 3.886 | 1.92 / 32.7 | element 4 |
| 9 | -11.9 | 1.377 | air |  |
| 10 | -7.528 | 1.35 | 1.85 / 18 | element 5 |
| 11 | -11.376 | 0.298 | air |  |
| 12 | -33.001 | 5.046 | 1.55 / 95 | element 6, asphere |
| 13 | -8.53 | 20.228 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.747 | 1.159E-04 | 3.424E-07 | 1.676E-08 | -7.124E-10 | -1.838E-12 |
| 6 | 0 | -1.285E-04 | 1.061E-08 | -3.409E-08 | 1.263E-09 | 0 |
| 12 | 0 | -6.106E-05 | -3.633E-07 | -2.844E-09 | -6.295E-11 | -1.212E-14 |
| 13 | -0.235 | 7.658E-05 | 8.896E-09 | 5.568E-09 | -1.874E-11 | -9.4E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.31 | mm | 0.0572 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 14.3714). The
  patent means something else, or the number was misread.
- The patent prints A10 of surface 2 as -7.124E-08. With -7.124e-10 the image of a point is 0.3 um
  wide per mm of focal length in place of 9, so the printed number is a misprint. The table has the
  corrected number.
