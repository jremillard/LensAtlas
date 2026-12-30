# Zoom lens, 5 elements, 6.2 to 17.5 mm, f/4.1 to 5.8

- lens: US5872660A/embodiment-3
- source: US5872660A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 17.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 5
aspheric surfaces. The focal length is 6.2 to 17.5 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 4.1 | not given | 11.948 | 3 | 0.072855 |
| 2 | 9.7 | 4.9 | not given | 5.714 | 5.704 | 0.070367 |
| 3 | 17.5 | 5.8 | not given | 0.9 | 11.644 | 0.064579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.113 | 0.6 | 1.6172 / 54 | element 1 |
| 2 | 3.892 | 1.8 | air |  |
| 3 | 10.951 | 1.5 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 16.583 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.979 | 2.2 | 1.618 / 63.39 | element 3 |
| 7 | -56.02 | 1.4 | air |  |
| 8 | -3.873 | 1 | 1.8335 / 21 | element 4, asphere |
| 9 | -6.534 | d9 | air | asphere |
| 10 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.8 | air |  |
| 12 | infinity | 1.2 | 1.58913 / 61.11 | element 5 |
| 13 | -14.546 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.3587E-04 | 8.4194E-06 | 3.9179E-07 | 3.4054E-09 | 1.4021E-11 |
| 4 | 0 | -1.237E-03 | -1.8644E-05 | -5.6261E-07 | -7.9166E-09 | -2.3214E-11 |
| 8 | 0 | 5.6124E-03 | 2.486E-04 | 1.9115E-05 | 2.2904E-08 | 3.331E-10 |
| 9 | 0 | 6.4424E-03 | 3.5386E-04 | 4.4117E-05 | 3.9756E-08 | 3.4076E-10 |
| 13 | 0 | -2.4105E-04 | -1.8396E-07 | -2.4052E-09 | -4.1534E-13 | -6.989E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 4, A4. The table gives -1.237E-04, and this file uses -1.237E-03
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 18 times smaller, and over the field 0.6 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
