# Miniature camera lens, 5 elements, 3.16 mm, f/2.4

- lens: US10088653B2/example-4
- source: US10088653B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.4
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.16 mm at f/2.4, with a half field
of 44.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.23 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0259 | 0.4542 | 1.5 / 81.6 | element 1, asphere |
| 2 | 2.4816 | 0.2029 | air | asphere |
| 3 | 373.761 | 0.2181 | 1.54 / 56.1 | element 2, asphere |
| 4 | -20.1471 | 0.2676 | air | asphere |
| 5 | -94.1094 | 0.2304 | 1.64 / 23.5 | element 3, asphere |
| 6 | 5.2053 | 0.299 | air | asphere |
| 7 | 3.717 | 0.6616 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.3029 | 0.2625 | air | asphere |
| 9 | -0.7813 | 0.24 | 1.54 / 56.1 | element 5, asphere |
| 10 | -315.5912 | 0.2053 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2005 | 1.0276E-01 | 9.5021E-01 | -7.7839E+00 | 3.8889E+01 | -1.0987E+02 | 1.6424E+02 | -1.011E+02 |
| 2 | -24.0841 | 1.8659E-01 | -3.1328E-01 | -8.1688E-01 | 7.0893E+00 | -2.7525E+01 | 3.9549E+01 | -1.5825E+01 |
| 3 | 97.4437 | -2.7985E-01 | 1.285E+00 | -1.4387E+01 | 7.5291E+01 | -2.2344E+02 | 3.3817E+02 | -1.8585E+02 |
| 4 | -123.7705 | -1.9955E-01 | -6.6397E-01 | 8.5898E+00 | -5.3083E+01 | 1.7467E+02 | -2.9363E+02 | 2.114E+02 |
| 5 | -83.8404 | -6.5558E-01 | 5.6606E-01 | 6.0399E-01 | -1.118E+01 | 3.6171E+01 | -5.3032E+01 | 3.0085E+01 |
| 6 | 4.6246 | -6.7201E-01 | 1.0111E+00 | -1.8882E+00 | 2.4683E+00 | -1.5795E+00 | 4.3779E-01 | -4.4438E-02 |
| 7 | -7.8003 | -2.2912E-01 | 2.1482E-01 | -2.7488E-01 | 1.4744E-01 | -1.8371E-02 | -6.1882E-03 | 1.3312E-03 |
| 8 | -10.5199 | -3.8113E-01 | 7.2563E-01 | -6.5148E-01 | 3.2067E-01 | -8.8557E-02 | 1.271E-02 | -7.3134E-04 |
| 9 | -1.157 | 2.2123E-01 | -5.2749E-02 | 6.096E-03 | -3.4378E-04 | 8.723E-06 | 1.4865E-08 | 1.5417E-08 |
| 10 | 100 | 1.3063E-02 | -2.7405E-02 | 6.385E-03 | -6.2064E-04 | 2.784E-05 | -5.3377E-07 | 2.3561E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 35.02 | mm | 0.28 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -7.65 | mm | 0.0612 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.85 | mm | 0.0148 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.43 | mm | 0.0114 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.14567),
  `f_element2` (calculated 35.4081), `f_element4` (calculated 1.87311), `f_element5` (calculated
  -1.45083). The patent means something else, or the number was misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
