# Wide-angle lens, 13 elements, 20.27 mm, f/1.84

- lens: US12298593B2/example-3
- source: US12298593B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.27
- f_number: 1.84
- half_field_deg: 48.26
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 13 elements and 4 aspheric surfaces. The focal
length is 20.27 mm at f/1.84, with a half field of 48.26 degrees.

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
- Half field: 48.2609 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.122 | 2.5 | 1.744 / 44.8 | element 1 |
| 2 | 25.5141 | 8.5243 | air |  |
| 3 | 54.3787 | 2 | 1.58887 / 61.13 | element 2 |
| 4 | 19.3078 | 12.0516 | air | asphere |
| 5 | -2541.0384 | 4.4832 | 1.903658 / 31.31 | element 3 |
| 6 | -89.4461 | 3.2029 | air |  |
| 7 | -55.7529 | 4.8378 | 1.62004 / 36.4 | element 4 |
| 8 | 31.5163 | 8.0322 | 1.8515 / 40.78 | element 5 |
| 9 | -603.105 | 0.2 | air |  |
| 10 | 44.5738 | 5.5569 | 1.8515 / 40.78 | element 6 |
| 11 | -295.577 | 5.6165 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 56.3391 | 4.1355 | 1.49782 / 82.57 | element 7 |
| 14 | -77.0418 | 2.0843 | 1.80809 / 22.74 | element 8 |
| 15 | 274.8271 | 2.2463 | air |  |
| 16 | 150 | 1.6 | 1.48749 / 70.32 | element 9 |
| 17 | infinity | 2 | air |  |
| 18 | infinity | 8.5521 | air |  |
| 19 | -43.8243 | 1.2 | 1.860999 / 37.1 | element 10, asphere |
| 20 | -57.8611 | 1.393 | air |  |
| 21 | 70.5507 | 6.9944 | 1.49782 / 82.57 | element 11 |
| 22 | -17.1866 | 3.6056 | air |  |
| 23 | -32.2891 | 1.3 | 1.68948 / 31.02 | element 12, asphere |
| 24 | 34.1671 | 2.2422 | air |  |
| 25 | 37.1466 | 3.3825 | 1.832199 / 40.1 | element 13, asphere |
| 26 | infinity | 16.2621 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 6.0162E-06 | 6.79387E-09 | -4.02993E-11 | 1.20323E-13 | -1.5113E-16 |
| 19 | -1 | -4.87007E-05 | -8.95876E-08 | -3.14165E-10 | -2.43481E-12 | -2.386E-14 |
| 23 | 4.5636 | 1.08484E-04 | -7.41132E-07 | 6.01375E-09 | -3.07989E-11 | 7.9304E-14 |
| 25 | 0 | -6.01745E-05 | 3.38304E-07 | -1.5892E-09 | 5.05882E-12 | -6.568E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.2698 | mm | 0.0811 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.86209 | mm | 0.0754 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 20.1631). The
  patent means something else, or the number was misread.
- The space after surface 11, 15, 18, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
