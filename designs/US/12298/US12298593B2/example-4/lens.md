# Wide-angle lens, 12 elements, 23 mm, f/1.85

- lens: US12298593B2/example-4
- source: US12298593B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23
- f_number: 1.85
- half_field_deg: 45.33
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 12 elements and 4 aspheric surfaces. The focal
length is 23 mm at f/1.85, with a half field of 45.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.3276 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.173 | 2.5 | 1.717 / 47.97 | element 1 |
| 2 | 28.0761 | 6.9819 | air |  |
| 3 | 54.1318 | 2 | 1.56883 / 56 | element 2 |
| 4 | 19.1358 | 12.2439 | air | asphere |
| 5 | -1386.9567 | 3.2295 | 1.903658 / 31.31 | element 3 |
| 6 | -106.4455 | 2.3599 | air |  |
| 7 | -63.4529 | 3.3027 | 1.62004 / 36.4 | element 4 |
| 8 | 29.5793 | 7.1269 | 1.8515 / 40.78 | element 5 |
| 9 | -2671.719 | 2.3092 | air |  |
| 10 | 42.2306 | 5.3571 | 1.8515 / 40.78 | element 6 |
| 11 | -303.1326 | 5.9052 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 58.1267 | 4.514 | 1.49782 / 82.57 | element 7 |
| 14 | -67.7518 | 2.515 | 1.80809 / 22.74 | element 8 |
| 15 | 464.6438 | 4.0403 | air |  |
| 16 | infinity | 8.5116 | air |  |
| 17 | -58.9498 | 2.0443 | 1.860999 / 37.1 | element 9, asphere |
| 18 | -56.5635 | 1.393 | air |  |
| 19 | 119.9079 | 7.3545 | 1.49782 / 82.57 | element 10 |
| 20 | -17.3792 | 3.7419 | air |  |
| 21 | -27.6859 | 1.3 | 1.68948 / 31.02 | element 11, asphere |
| 22 | 41.8186 | 1.7994 | air |  |
| 23 | 39.3203 | 3.4174 | 1.80835 / 40.55 | element 12, asphere |
| 24 | infinity | 18.4523 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 26 | infinity | 0.9866 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 1.01451E-05 | 3.09662E-10 | 2.61797E-11 | -5.26695E-14 | 4.911E-17 |
| 17 | -1 | -4.44232E-05 | -7.92259E-08 | -9.22854E-10 | 6.75991E-12 | -5.7395E-14 |
| 21 | 1.0933 | 1.10413E-04 | -7.62492E-07 | 5.30334E-09 | -2.2514E-11 | 4.0859E-14 |
| 23 | 0 | -7.16079E-05 | 4.39983E-07 | -2.36885E-09 | 7.66187E-12 | -1.0235E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.092 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.03884 | mm | 0.0842 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 22.3835). The
  patent means something else, or the number was misread.
- The space after surface 11, 15, 16, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
