# Miniature camera lens, 4 elements, 1.05 mm, f/2.08

- lens: US11333843B2/embodiment-5
- source: US11333843B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2.08
- half_field_deg: 37.87
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece dual waveband
optical lens system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.05 mm at
f/2.08, with a half field of 37.87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.012 | air | stop |
| 2 | 0.784 | 0.293 | 1.54 / 56 | element 1, asphere |
| 3 | -0.914 | 0.099 | air | asphere |
| 4 | -0.302 | 0.161 | 1.64 / 22.46 | element 2, asphere |
| 5 | -0.559 | 0.02 | air | asphere |
| 6 | -6.837 | 0.178 | 1.54 / 56 | element 3, asphere |
| 7 | -0.528 | 0.021 | air | asphere |
| 8 | 0.685 | 0.157 | 1.54 / 56 | element 4, asphere |
| 9 | 0.351 | 0.351 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -14.586 | 2.1283E+00 | -3.3566E+01 | 3.6495E+02 | -9.1784E+03 | 7.0879E+04 | -3.6678E+05 | 9.3584E+05 |
| 3 | 4.1748 | -4.6581E+00 | 3.5925E+01 | -1.0411E+03 | 1.3833E+04 | -8.5167E+04 | 2.1735E+05 | 3.6528E+03 |
| 4 | -0.62391 | -4.0508E+00 | 1.4245E+02 | -1.663E+03 | 1.6096E+04 | -7.6586E+04 | 1.9798E+05 | -3.1493E+05 |
| 5 | -0.079467 | -4.5178E+00 | 1.1617E+02 | -1.2863E+03 | 8.8316E+03 | -3.2896E+04 | 5.7773E+04 | 3.2933E+03 |
| 6 | 101.93 | 2.4936E+00 | -1.6534E+01 | 1.3919E+02 | -4.68E+03 | 5.2398E+04 | -2.6923E+05 | 5.4162E+05 |
| 7 | -8.738 | 5.3854E+00 | -8.0347E+01 | 8.366E+02 | -5.0456E+03 | 1.4236E+04 | -4.2064E+03 | -3.9243E+04 |
| 8 | -14.669 | -1.5761E-01 | -7.5482E+01 | 8.669E+02 | -4.7867E+03 | 1.325E+04 | -1.2816E+04 | -8.1541E+03 |
| 9 | -4.8111 | -3.9882E+00 | 1.6202E+01 | -4.144E+01 | 3.257E+01 | 7.1844E+01 | -1.369E+02 | -2.438E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.05917). The
  patent means something else, or the number was misread.
