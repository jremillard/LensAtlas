# Wide-angle lens, 13 elements, 20.4 mm, f/1.87

- lens: US12298593B2/example-2
- source: US12298593B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.4
- f_number: 1.87
- half_field_deg: 48.08
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 13 elements and 4 aspheric surfaces. The focal
length is 20.4 mm at f/1.87, with a half field of 48.08 degrees.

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
- Half field: 48.0803 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.6637 | 2.3 | 1.744 / 44.8 | element 1 |
| 2 | 29.1933 | 8.8855 | air |  |
| 3 | 80.9611 | 2 | 1.58887 / 61.13 | element 2 |
| 4 | 18.6119 | 11.2072 | air | asphere |
| 5 | 363.7622 | 4.9254 | 1.903658 / 31.31 | element 3 |
| 6 | -101.1501 | 2.7468 | air |  |
| 7 | -54.6987 | 5 | 1.62004 / 36.4 | element 4 |
| 8 | 32.2537 | 8.4862 | 1.8515 / 40.78 | element 5 |
| 9 | 1296.4983 | 0.2 | air |  |
| 10 | 45.2794 | 5.998 | 1.8515 / 40.78 | element 6 |
| 11 | -141.1734 | 5.7481 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 41.5816 | 4.4074 | 1.49782 / 82.57 | element 7 |
| 14 | -76.5015 | 1.2 | 1.80809 / 22.74 | element 8 |
| 15 | 129.2012 | 4.155 | air |  |
| 16 | infinity | 2 | air |  |
| 17 | 340.8668 | 1.2 | 1.48749 / 70.32 | element 9 |
| 18 | 102.221 | 6.4768 | air |  |
| 19 | -96.3223 | 2.0483 | 1.860999 / 37.1 | element 10, asphere |
| 20 | -78.6357 | 1.393 | air |  |
| 21 | 60.1667 | 7.9457 | 1.49782 / 82.57 | element 11 |
| 22 | -18.5027 | 3.7053 | air |  |
| 23 | -27.6858 | 1.3 | 1.68948 / 31.02 | element 12, asphere |
| 24 | 44.6169 | 1.9137 | air |  |
| 25 | 37.7956 | 2.4912 | 1.832199 / 40.1 | element 13, asphere |
| 26 | infinity | 16.6751 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 8.02959E-06 | 2.44201E-09 | 1.15819E-11 | -5.28374E-15 | 2.0308E-17 |
| 19 | -1 | -3.96671E-05 | -9.87679E-08 | 2.89585E-11 | -4.23597E-12 | -1.7965E-16 |
| 23 | 0.5084 | 1.22824E-04 | -8.31232E-07 | 5.29431E-09 | -2.1401E-11 | 3.563E-14 |
| 25 | 0 | -8.30036E-05 | 4.42223E-07 | -2.36224E-09 | 7.62005E-12 | -9.6482E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.4 | mm | 0.0816 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.27514 | mm | 0.0771 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 20.0896). The
  patent means something else, or the number was misread.
- The space after surface 11, 15, 18, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
