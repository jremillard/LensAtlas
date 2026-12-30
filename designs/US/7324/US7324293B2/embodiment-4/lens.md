# Camera lens, 8 elements, 20.6 mm, f/3.3

- lens: US7324293B2/embodiment-4
- source: US7324293B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 3.3
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements and
one aspheric surface. The focal length is 20.6 mm at f/3.3, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.7 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.085 | 2.36 | 1.66672 / 48.3 | element 1 |
| 2 | 132.629 | 0.1 | air |  |
| 3 | 17.984 | 1.2 | 1.778 / 47.4 | element 2, asphere |
| 4 | 7.824 | 4.57 | air |  |
| 5 | 46.388 | 1.2 | 1.788 / 47.4 | element 3 |
| 6 | 9.486 | 1.81 | air |  |
| 7 | 15.715 | 2.93 | 1.76182 / 26.5 | element 4 |
| 8 | -54.289 | 4.94 | air |  |
| 9 | 247.462 | 2.18 | 1.58313 / 59.4 | element 5 |
| 10 | -22.838 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | 34.59 | 0.82 | air |  |
| 12 | -192.776 | 2.87 | 1.497 / 81.6 | element 7 |
| 13 | -10.72 | 0.1 | air |  |
| 14 | -74.221 | 1.94 | 1.6968 / 55.5 | element 8 |
| 15 | -20.527 | 37.558903 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.1989E-05 | -3.2959E-08 | 1.162E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 37.5589). The
  patent means something else, or the number was misread.
