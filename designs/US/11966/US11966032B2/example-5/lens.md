# Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.55 to 6.4

- lens: US11966032B2/example-5
- source: US11966032B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.55 to 6.4
- half_field_deg: 43.695 to 15.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 10 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.55 to 6.4, with a half field of
43.695 to 15.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.55 | 43.695 | 23.92 | 5.33 | 3.62 | 10.455463 |
| 2 | 35 | 5.17 | 21.475 | 6.34 | 9.36 | 12.37 | 10.462402 |
| 3 | 48.5 | 6.4 | 15.95 | 2 | 11.5 | 18.77 | 10.466219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.5188 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.5237 | 0.1 | 1.56093 / 36.64 | element 2 |
| 3 | 12.2879 | 4.97 | air | asphere |
| 4 | 18.9482 | 2.47 | 1.92286 / 20.88 | element 3 |
| 5 | 28.9505 | d5 | air |  |
| 6 | 13.5032 | 1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 11.0874 | 3.3 | 1.72916 / 54.61 | element 5 |
| 8 | 22.365 | 1.5 | air |  |
| 9 | infinity | 1.92 | air | stop |
| 10 | 8.9895 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 6.4452 | 4.4 | 1.496997 / 81.61 | element 7 |
| 12 | -92.6886 | 1.5 | air |  |
| 13 | 12.5893 | 0.9 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 10.8067 | d14 | air |  |
| 15 | -25.957 | 1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 50 | d16 | air | asphere |
| 17 | 9009.6763 | 4.17 | 1.953747 / 32.32 | element 10 |
| 18 | -37.5109 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.4761E-05 | 3.37093E-08 | 2.20559E-10 | -1.76168E-12 |
| 6 | 0 | -6.44422E-06 | -3.63219E-07 | 1.0386E-08 | -1.25875E-10 |
| 13 | 0 | -1.14297E-04 | 6.12084E-07 | -7.62496E-08 | 2.35513E-09 |
| 15 | 0 | -1.32259E-04 | 3.59497E-06 | -3.3448E-08 | 6.16335E-11 |
| 16 | 0 | -8.78501E-05 | 3.61823E-06 | -5.19557E-08 | 2.89309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.45 | mm | 0.0418 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.695 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.45 | mm | 0.0418 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.45 | mm | 0.0418 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.868). The
  patent means something else, or the number was misread.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
