# Camera lens, 11 elements, 34.141 mm, f/1.86

- lens: US12298593B2/example-8
- source: US12298593B2
- example: Example 8, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.141
- f_number: 1.86
- half_field_deg: 32.52
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 11 elements and 3 aspheric surfaces. The focal
length is 34.141 mm at f/1.86, with a half field of 32.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5164 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1384.5606 | 2.4 | 1.51823 / 58.82 | element 1 |
| 2 | 22.7521 | 19.5726 | air | asphere |
| 3 | -210.4727 | 2 | 1.60342 / 38.03 | element 2 |
| 4 | 34.8221 | 11.0013 | 1.83481 / 42.73 | element 3 |
| 5 | -98.9663 | 0.2 | air |  |
| 6 | 41.5127 | 8.8597 | 1.83481 / 42.73 | element 4 |
| 7 | -70.1358 | 1.6 | 1.64769 / 33.72 | element 5 |
| 8 | 41.7744 | 5.7439 | air |  |
| 9 | 30.8554 | 5.2069 | 1.49782 / 82.57 | element 6 |
| 10 | -344.9897 | 1.2 | 1.6727 / 32.18 | element 7 |
| 11 | 59.437 | 4 | air |  |
| 12 | infinity | 9.1921 | air | stop |
| 13 | -128.3993 | 1.8 | 1.83481 / 42.73 | element 8, asphere |
| 14 | 316.2495 | 1.393 | air |  |
| 15 | 98.6994 | 10.2289 | 1.49782 / 82.57 | element 9 |
| 16 | -18.9378 | 3.1853 | air | asphere |
| 17 | -47.2364 | 3.0654 | 1.90265 / 35.72 | element 10 |
| 18 | -35.8672 | 5.9831 | air |  |
| 19 | -30.0877 | 1.4 | 1.688931 / 31.07 | element 11 |
| 20 | -1077.5863 | 14.3679 | air |  |
| 21 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 22 | infinity | 0.9778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 8.60806E-06 | -2.3385E-09 | 3.59347E-11 |
| 13 | -1 | -3.09776E-05 | -8.13151E-08 | -2.38297E-10 |
| 16 | 0 | 4.53043E-07 | -2.70015E-08 | 4.55831E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.1413 | mm | 0.137 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface with power |  | 53.1934 | mm | 0.213 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 16.9457). The
  patent means something else, or the number was misread.
- The space after surface 8, 11, 12, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
