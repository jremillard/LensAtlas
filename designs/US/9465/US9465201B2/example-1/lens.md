# Camera lens, 6 elements, 10.313 mm

- lens: US9465201B2/example-1
- source: US9465201B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.313
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 10.313 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7773 | 1.72 | 1.5168 / 64.2 | element 1 |
| 2 | 4.5935 | 1.82 | air |  |
| 3 | 6.1326 | 2.51 | 1.59201 / 67 | element 2, asphere |
| 4 | -18.128 | 0.22 | air | asphere |
| 5 | infinity | 1.93 | air | stop |
| 6 | -18.2093 | 0.75 | 1.68893 / 31.1 | element 3 |
| 7 | 5.7297 | 1.11 | air |  |
| 8 | 39.9275 | 2.95 | 1.59201 / 57 | element 4, asphere |
| 9 | -7.1612 | 0.18 | air | asphere |
| 10 | 7.7689 | 2.44 | 1.883 / 40.8 | element 5 |
| 11 | -73.3837 | 1.03 | air |  |
| 12 | -8.0982 | 0.88 | 1.80518 / 25.4 | element 6 |
| 13 | infinity | 3.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.6870566 | -2.8074117E-04 | 9.6420819E-04 | -1.7208994E-04 | -3.4717313E-03 | 3.9182835E-03 | -1.8684657E-03 | 4.2031828E-04 |
| 4 | 7.3206341 | -2.2850769E-03 | 3.9573335E-03 | 1.0374983E-03 | -4.5621582E-03 | 3.7234373E-03 | -1.4197649E-03 | 2.6482129E-04 |
| 8 | -11 | -5.5467889E-03 | 8.0825319E-03 | -3.2481687E-03 | -2.8146906E-04 | 1.2791656E-03 | -6.9463643E-04 | 1.6518466E-04 |
| 9 | -9.9894811 | -2.6395157E-03 | -6.8791095E-04 | -7.6347843E-04 | -7.4918278E-04 | 1.1367071E-03 | -5.3862084E-04 | 1.1554862E-04 |

| surface | A10 |
|---|---|
| 3 | -3.6955448E-05 |
| 4 | -1.9068712E-05 |
| 8 | -1.5622223E-05 |
| 9 | -9.7730725E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.313 | mm | 0.0413 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -26.526 | mm | 0.212 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -6.199 | mm | 0.0496 | printed | lens table of Example 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -9.965 | mm | 0.0797 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element6` (calculated
  -10.0576). The patent means something else, or the number was misread.
