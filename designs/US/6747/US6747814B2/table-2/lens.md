# Camera lens, 5 elements, 5.6 mm, f/2.86

- lens: US6747814B2/table-2
- source: US6747814B2
- example: Table 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 2.86
- half_field_deg: 31.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nidec Copal Corporation from the patent "Wide-angle lens". It has 5 elements and
one aspheric surface. The focal length is 5.6 mm at f/2.86, with a half field of 31.55 degrees.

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
- Half field: 31.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.795 | 0.8 | 1.62041 / 60.3 | element 1 |
| 2 | 3.433 | 1.2 | air |  |
| 3 | 12.6 | 1.8 | 1.8061 / 33.3 | element 2 |
| 4 | -7.583 | 0.7 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -4.487 | 0.8 | 1.80518 / 25.5 | element 3 |
| 7 | 7.358 | 3 | 1.713 / 53.9 | element 4 |
| 8 | -4.24 | 0.3 | air |  |
| 9 | 13.223 | 2 | 1.60602 / 57.4 | element 5, asphere |
| 10 | -32.373 | 4.826 | air |  |
| 11 | infinity | 2.254 | 1.5168 / 64.2 |  |
| 12 | infinity | 1.000423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.25352 | -8.83422E-04 | 9.30408E-05 | -1.94193E-05 | 1.15679E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 11.9 | mm | 0.051 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 8.08042). The
  patent means something else, or the number was misread.
