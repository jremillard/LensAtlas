# Zoom lens, 16 elements, 82.4 mm, f/4.6

- lens: US8081390B2/example-2
- source: US8081390B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.4
- f_number: 4.6
- half_field_deg: 0.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 16 elements with spherical surfaces only. The focal
length is 82.4 mm at f/4.6, with a half field of 0.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.7439 | 3.6 | 1.79504 / 28.7 | element 1 |
| 2 | 111.1554 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -287.913 | 0.2 | air |  |
| 4 | 80.3918 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 294.8146 | 4.45 | air |  |
| 6 | -437.3943 | 1.8 | 1.83481 / 42.7 | element 4 |
| 7 | 55.5806 | 4 | air |  |
| 8 | -335.8995 | 1.7 | 1.72916 / 54.7 | element 5 |
| 9 | 40.5343 | 5 | 1.7847 / 26.3 | element 6 |
| 10 | -254.6206 | 5.2 | air |  |
| 11 | -63.826 | 2 | 1.734 / 51.5 | element 7 |
| 12 | 775.2289 | 21.82 | air |  |
| 13 | 91.631 | 5.5 | 1.60311 / 60.7 | element 8 |
| 14 | -97.1523 | 0.2 | air |  |
| 15 | 93.2203 | 5.2 | 1.49782 / 82.6 | element 9 |
| 16 | -86.4633 | 2 | 1.80809 / 22.8 | element 10 |
| 17 | -156.6859 | 1.6 | air |  |
| 18 | infinity | 12.74 | air | stop |
| 19 | -51.6524 | 2.5 | 1.48749 / 70.5 | element 11 |
| 20 | -169.2097 | 48.94 | air |  |
| 21 | 203.9117 | 2.9 | 1.48749 / 70.5 | element 12 |
| 22 | -81.3372 | 0.2 | air |  |
| 23 | 60.5772 | 5.1 | 1.48749 / 70.5 | element 13 |
| 24 | -46.7896 | 1.5 | 1.80518 / 25.4 | element 14 |
| 25 | -118.9322 | 26.98 | air |  |
| 26 | -142.6521 | 4 | 1.80518 / 25.4 | element 15 |
| 27 | -27.4184 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 62.3203 | 39.682128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.4 | mm | 0.33 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41 | mm | 0.164 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 39.6821). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 18, 20, 25 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
