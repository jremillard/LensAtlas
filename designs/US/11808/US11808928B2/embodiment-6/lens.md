# Zoom lens, 5 elements, 0.62 mm, f/2.07

- lens: US11808928B2/embodiment-6
- source: US11808928B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.62
- f_number: 2.07
- half_field_deg: 66.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Combined zoom dual-camera lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 0.62 mm at f/2.07, with a
half field of 66.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 412.1204 from surface 1.
- Stop: 0.05 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.5161 | 0.24 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.0919 | 0.8086 | air | asphere |
| 3 | 1.648 | 0.5907 | 1.67 / 20.4 | element 2, asphere |
| 4 | 97.9056 | 0.0929 | air | asphere |
| 5 | -6.8235 | 0.7732 | 1.55 / 56.1 | element 3, asphere |
| 6 | -1.5338 | 0.1143 | air | asphere |
| 7 | 2.3218 | 0.24 | 1.67 / 20.4 | element 4, asphere |
| 8 | 1.0503 | 0.0616 | air | asphere |
| 9 | 2.2001 | 0.4966 | 1.54 / 55.9 | element 5, asphere |
| 10 | -0.6938 | 0.3125 | air | asphere |
| 11 | infinity | 0.2164 | 1.52 / 64.2 |  |
| 12 | infinity | 0.6532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.8783 | 0.71496 | -0.73904 | 0.54648 | -0.28835 | 0.10601 | -0.026372 | 0.0042289 | -0.00039459 | 1.6282e-05 |
| 2 | 0.0752 | 0.43695 | -0.24807 | 6.0866 | -10.806 | -25.738 | 126.62 | -195.21 | 132.99 | -33.842 |
| 3 | 0.608 | -0.35564 | 1.5736 | -2.4402 | -6.3089 | 40.733 | -95.195 | 113.47 | -67.782 | 16.087 |
| 4 | -98.9919 | -0.47575 | 5.5834 | -32.705 | 106.84 | -227.86 | 336.24 | -332.68 | 194.81 | -49.953 |
| 5 | 66.9059 | -0.51756 | 8.1921 | -76.597 | 422.39 | -1539.6 | 3834.3 | -6302.7 | 6123 | -2643.9 |
| 6 | 11.556 | -0.15813 | -4.1133 | 392.09 | -9317 | 129990 | -1123600 | 5975400 | -18003000 | 23801000 |
| 7 | -42.0006 | -2.0165 | 40.507 | -1771.6 | 53228 | -1039000 | 12917000 | -98612000 | 421000000 | -768910000 |
| 8 | -1.6329 | -1.7883 | 7.7916 | 38.408 | -1692.7 | 20158 | -133550 | 517700 | -1092100 | 962480 |
| 9 | 10.7394 | -0.69094 | 7.8189 | -32.611 | 113.01 | -670.54 | 3724.4 | -12121 | 20478 | -14190 |
| 10 | 0 | 0.42795 | 2.299 | -22.487 | 271.18 | -1710 | 6686.4 | -14846 | 16782 | -7276.7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.62 | mm | 0.005 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.6532 | mm | 0.012 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 0.6152 mm and the patent prints 0.62. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The image distance `bf` is 0.016 mm longer than the table gives, because the indices are printed
  with two decimals only.
