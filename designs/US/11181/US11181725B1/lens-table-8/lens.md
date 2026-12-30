# Camera lens, 7 elements, 2.488 mm, f/2.1

- lens: US11181725B1/lens-table-8
- source: US11181725B1
- example: Lens table 8, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.488
- f_number: 2.1
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Wide-angle hyperspectral lenses". It has 7 elements and one aspheric
surface. The focal length is 2.488 mm at f/2.1, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.51387 | 0.75 | 1.805189 / 25.47729 | element 1 |
| 2 | 2.913425 | 2.542139 | air |  |
| 3 | -3.56499 | 0.41003 | 1.592824 / 68.624378 | element 2 |
| 4 | 23.21659 | 0.285732 | air |  |
| 5 | -106.072 | 1.990305 | 1.774002 / 49.604291 | element 3 |
| 6 | -5.01782 | 0.08525 | air |  |
| 7 | 3.699987 | 1.709776 | 1.910826 / 35.255728 | element 4 |
| 8 | 7.249787 | 1.680685 | air |  |
| 9 | infinity | 0.067821 | air | stop |
| 10 | 3.705912 | 1.293843 | 1.592824 / 68.624378 | element 5 |
| 11 | -1.97141 | 0.447431 | 1.846666 / 23.787324 | element 6 |
| 12 | 9.032643 | 1.062894 | air |  |
| 13 | 4.139499 | 1.770446 | 1.608858 / 57.965801 | element 7, asphere |
| 14 | -9.27378 | 0.5 | air | asphere |
| 15 | infinity | 0.5 | 1.516797 / 64.212351 |  |
| 16 | infinity | 0.724835 | air |  |
| 17 | infinity | 0.4 | 1.5168 / 64.167336 |  |
| 18 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -4.176196E-03 | 2.551296E-04 | 0 |
| 14 | 0 | 5.408879E-04 | -1.377101E-04 | 4.3509E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.488 | mm | 0.00995 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
