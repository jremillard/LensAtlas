# Camera lens, 6 elements, 10.64 mm, f/2.83

- lens: US6977778B2/example-1
- source: US6977778B2
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.64
- f_number: 2.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has
6 elements and 6 aspheric surfaces. The focal length is 10.64 mm at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.811 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.592 | 3.8 | air | asphere |
| 3 | 12.026 | 2.4 | 1.76182 / 26.61 | element 2 |
| 4 | 22.385 | 7.49 | air |  |
| 5 | infinity | 0.921 | air | stop |
| 6 | 6.748 | 3.5 | 1.8042 / 46.5 | element 3 |
| 7 | -14.297 | 1.373 | 1.76182 / 26.61 | element 4 |
| 8 | 7.648 | 0.9 | air |  |
| 9 | 5.044 | 2 | 1.53048 / 55.72 | element 5, asphere |
| 10 | 5.901 | 8.5 | air | asphere |
| 11 | 18.125 | 2.7 | 1.53048 / 55.72 | element 6, asphere |
| 12 | -25.829 | 1.843 | air | asphere |
| 13 | infinity | 1 | 1.54426 / 69.6 |  |
| 14 | infinity | 1.1054 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.7591991E-04 | -6.4950482E-06 | 5.4269906E-08 | -1.1988656E-11 |
| 2 | 0 | 9.6674742E-06 | -7.4344148E-06 | -2.1624316E-07 | 0 |
| 9 | 0 | -8.8845699E-04 | -7.3338461E-05 | -8.4030691E-06 | 0 |
| 10 | 0 | 1.5840302E-03 | -5.1100785E-05 | -1.0257398E-05 | 0 |
| 11 | 0 | -9.9503991E-05 | 5.1667889E-06 | -4.6404411E-07 | 0 |
| 12 | 0 | 2.2481787E-04 | -5.222115E-05 | 3.1075493E-06 | -8.4711411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.64 | mm | 0.0426 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06977778-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 10: 8.5 here, 8.68876 there.
