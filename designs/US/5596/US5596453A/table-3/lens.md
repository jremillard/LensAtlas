# Zoom lens, 9 elements, 28.993 to 81.847 mm, f/3.68 to 10.39

- lens: US5596453A/table-3
- source: US5596453A
- example: Table 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.993 to 81.847
- f_number: 3.68 to 10.39
- half_field_deg: 37.04 to 14.82
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 28.993 to 81.847 mm at f/3.68 to 10.39, with a
half field of 37.04 to 14.82 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.993 | 3.68 | 37.04 | 7.031 | 8.05 |
| 2 | 81.847 | 10.39 | 14.82 | 2.06 | 53.36 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.243 | 2.3 | 1.54072 / 47.2 | element 1 |
| 2 | 90.144 | 0.95 | air |  |
| 3 | -28.817 | 3.5 | 1.834 / 37.34 | element 2 |
| 4 | 9.32 | 0.5 | air |  |
| 5 | 14.283 | 3.71 | 1.69895 / 30.05 | element 3 |
| 6 | -36.931 | 0.1 | air |  |
| 7 | 29.512 | 3.14 | 1.497 / 81.61 | element 4 |
| 8 | -7.44 | 3.36 | 1.834 / 37.34 | element 5 |
| 9 | -13.946 | 0.1 | air |  |
| 10 | -86.53 | 1.92 | 1.5168 / 64.2 | element 6 |
| 11 | -12.051 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -27.449 | 3.11 | 1.72342 / 37.99 | element 7, asphere |
| 14 | -14.671 | 1.5 | air | asphere |
| 15 | -9.182 | 1.75 | 1.72 / 50.34 | element 8 |
| 16 | -25.279 | 2.91 | air |  |
| 17 | -9.527 | 1.3 | 1.713 / 53.94 | element 9 |
| 18 | -24.072 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -14.2260442053 | 9.457734331332E-05 | 4.974152040778E-06 | -5.781046970933E-08 | 5.486767653756E-10 |
| 14 | -0.676377705 | 3.996822694902E-05 | 2.492726584456E-06 | -1.881033826834E-09 | -1.214108316474E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.993 | mm | 0.116 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.05 | mm | 0.17 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 81.847 | mm | 0.327 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.36 | mm | 0.17 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
