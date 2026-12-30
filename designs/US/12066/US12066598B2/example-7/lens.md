# Camera lens, 12 elements, 20.51 mm, f/1.85

- lens: US12066598B2/example-7
- source: US12066598B2
- example: Example 7, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.51
- f_number: 1.85
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, lens apparatus, and image
capturing apparatus". It has 12 elements and one aspheric surface. The focal length is 20.51 mm at
f/1.85, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.207 | 1.57 | 1.48749 / 70.2 | element 1 |
| 2 | 17.164 | 7.36 | air |  |
| 3 | 68.945 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 21.981 | 14.04 | air |  |
| 5 | 28.19 | 6.15 | 1.90043 / 37.4 | element 3 |
| 6 | -24.474 | 1 | 1.8 / 29.8 | element 4 |
| 7 | -425.753 | 6.35 | air |  |
| 8 | infinity | 1.85 | air | stop |
| 9 | 81.838 | 1.37 | 1.7725 / 49.6 | element 5 |
| 10 | -2397.97 | 3.06 | air |  |
| 11 | -20.494 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 32.211 | 2.71 | 1.497 / 81.5 | element 7 |
| 13 | -77.068 | 0.33 | air |  |
| 14 | 153.315 | 3.46 | 1.58313 / 59.4 | element 8 |
| 15 | -44.555 | 0.78 | air | asphere |
| 16 | 116.756 | 4.56 | 1.8515 / 40.8 | element 9 |
| 17 | -32.391 | 1.5 | air |  |
| 18 | -73.624 | 1.74 | 1.83481 / 42.7 | element 10 |
| 19 | -45.53 | 10.5 | air |  |
| 20 | -23.824 | 1.57 | 1.57501 / 41.5 | element 11 |
| 21 | -58.211 | 1.57 | 1.72916 / 54.7 | element 12 |
| 22 | -45.493 | 11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 2.43759E-05 | -2.41897E-08 | 1.11961E-09 | -1.07335E-11 | 3.35241E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.51 | mm | 0.082 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| ih | image height of the chief ray, magnitude | 37.1 deg | 18.45 | mm | 0.369 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 14.0817). The
  patent means something else, or the number was misread.
- The space after surface 17 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
