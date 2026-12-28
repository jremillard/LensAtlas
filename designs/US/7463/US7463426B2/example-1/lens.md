# Camera lens, 8 elements, 4.72 mm, f/2.51

- lens: US7463426B2/example-1
- source: US7463426B2
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 2.51
- half_field_deg: 36.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus". It has 8 elements
and 3 aspheric surfaces. The focal length is 4.72 mm at f/2.51, with a half field of 36.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.565 | 5.2 | 1.48749 / 70.2 | element 1 |
| 2 | 209.071 | 0.9 | air |  |
| 3 | -50.484 | 1 | 1.85961 / 40.3 | element 2, asphere |
| 4 | 9.037 | 2.56 | air |  |
| 5 | infinity | 8 | 1.7725 / 49.6 |  |
| 6 | infinity | 0.95 | air |  |
| 7 | -15.718 | 0.5 | 1.83481 / 42.7 | element 3 |
| 8 | 9.917 | 0.46 | air |  |
| 9 | 11.851 | 1.9 | 1.84666 / 23.9 | element 4 |
| 10 | -24.411 | 11.5 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 5.968 | 1.7 | 1.6935 / 53.2 | element 5, asphere |
| 13 | -26.051 | 0.12 | air |  |
| 14 | 6.415 | 1.6 | 1.6968 / 55.5 | element 6 |
| 15 | 182.351 | 0.5 | 1.84666 / 23.9 | element 7 |
| 16 | 3.502 | 6.87 | air |  |
| 17 | 10.689 | 2 | 1.73077 / 40.5 | element 8, asphere |
| 18 | -34.695 | 1.5 | air |  |
| 19 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.7979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -42.3949 | 1.4282E-04 | -1.19268E-06 | 5.47717E-09 | -2.94385E-12 |
| 12 | -2.05313 | 5.58921E-04 | 7.98734E-06 | -3.86674E-06 | 2.43428E-07 |
| 17 | 0.546772 | -2.72057E-04 | 7.02856E-06 | -6.64417E-07 | 1.37919E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07463426-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
