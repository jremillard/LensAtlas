# Camera lens, 3 elements, 100 mm, f/2.9

- lens: US5636065A/embodiment-7
- source: US5636065A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Triplet lens system". It has 3 elements
and 2 aspheric surfaces. The focal length is 100 mm at f/2.9, with a half field of 31.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.152 | 11.55 | 1.772 / 49.66 | element 1 |
| 2 | 117.411 | 2.38 | air |  |
| 3 | -108.998 | 2.9 | 1.683 / 30.85 | element 2, asphere |
| 4 | 32.069 | 5.24 | air | asphere |
| 5 | 108.582 | 7.33 | 1.799 / 42.24 | element 3 |
| 6 | -86.049 | 78.081907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.2883E-06 | -1.2305E-08 | 2.5421E-11 | -2.6046E-14 |
| 4 | 0 | 4.8639E-06 | -3.6841E-10 | -3.7292E-11 | 9.3997E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.975 | mm | 0.3 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 78.0819). The
  patent means something else, or the number was misread.
- Stop: the stop is behind the last surface. It does not say at what distance, so surface 6 next to
  it is used.
