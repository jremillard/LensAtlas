# Zoom lens, 6 elements, 28.12 to 56.29 mm, f/4 to 8.01

- lens: US5757556A/example-1
- source: US5757556A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.12 to 56.29
- f_number: 4 to 8.01
- half_field_deg: 37.55 to 21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 28.12 to 56.29 mm at f/4 to 8.01, with a half field of 37.55 to 21
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.52 behind surface 4, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 28.12 | 4 | 37.55 | 9.39 | 6.858179 |
| 2 | 41.25 | not given | not given | 4.24 | 20.29418 |
| 3 | 56.29 | 8.01 | 21 | 1.3 | 35.61193 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.91 | 1.63 | 1.517417 / 52.4 | element 1 |
| 2 | 16.6 | 0.76 | air |  |
| 3 | -148.98 | 1.38 | 1.6779 / 55.3 | element 2 |
| 4 | 103.5 | 3.04 | air | asphere |
| 5 | 50.9 | 1.25 | 1.84666 / 23.8 | element 3 |
| 6 | 21.14 | 1.19 | air |  |
| 7 | 26.78 | 3.39 | 1.583126 / 59.4 | element 4 |
| 8 | -11.21 | d8 | air |  |
| 9 | -30.61 | 2.63 | 1.6727 / 32.1 | element 5 |
| 10 | -18.88 | 4.13 | air | asphere |
| 11 | -10.31 | 1.38 | 1.743198 / 49.3 | element 6 |
| 12 | -83.96 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.749E-04 | 2.909E-06 | -1.368E-08 | 0 |
| 10 | 0 | -5.095E-05 | 2.568E-07 | -9.24E-09 | 2.506E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.12 | mm | 0.112 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 41.25 | mm | 0.165 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 56.29 | mm | 0.225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 56.0107). The
  patent means something else, or the number was misread.
