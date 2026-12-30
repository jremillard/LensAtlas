# Camera lens, 7 elements, 8.44 mm, f/4.32

- lens: US11971608B2/table-13
- source: US11971608B2
- example: Table 13, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.44
- f_number: 4.32
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly". It
has 7 elements and 5 aspheric surfaces. The focal length is 8.44 mm at f/4.32.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9 | 1.78 | 1.81 / 41 | element 1, asphere |
| 2 | 3.7 | 8.15 | air | asphere |
| 3 | -15.4 | 3.1 | 1.49 / 70.42 | element 2 |
| 4 | 15 | 3.84 | 1.88 / 40.81 | element 3 |
| 5 | -42.7 | 0.1 | air |  |
| 6 | infinity | 0.1 | air | stop |
| 7 | 18.3 | 2 | 1.62 / 63.41 | element 4 |
| 8 | -26.5 | 0.19 | air |  |
| 9 | 12 | 3.2 | 1.62 / 63.41 | element 5, asphere |
| 10 | -13.2 | 1.85 | 1.76 / 27.55 | element 6 |
| 11 | 6.6 | 3 | 1.74 / 49.34 | element 7 |
| 12 | 46 | 2.7 | air | asphere |
| 13 | infinity | 0.55 | 1.52 / 64.21 |  |
| 14 | infinity | 2.1 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.21 | asphere |
| 16 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.1953 | 8.1699E-04 | -5.3448E-05 | 1.1829E-06 | -1.3164E-08 | 1.1968E-10 |
| 2 | -1.7777 | 1.5885E-03 | -9.3414E-05 | 1.3828E-06 | -7.0601E-08 | 5.3157E-11 |
| 9 | 0.1786 | 1.9528E-05 | 9.712E-08 | -1.1842E-08 | 2.243E-10 | -3.468E-12 |
| 12 | 73.4567 | 4.086E-04 | 2.9432E-06 | -3.1098E-07 | 1.8866E-08 | -1.0747E-09 |
| 15 | 0 | 0 | 0 | 0 | 0 | 8.15E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.44 | mm | 0.045 | printed | text of the example in text.md |
| bf | paraxial focus from the last surface with power |  | 7.75 | mm | 0.031 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.44366). The
  patent means something else, or the number was misread.
- Focal length: the table gives 8.475 mm and the patent prints 8.44. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
