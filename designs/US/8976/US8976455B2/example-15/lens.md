# Projection lens, 18 elements, 10 mm, f/2.48

- lens: US8976455B2/example-15
- source: US8976455B2
- example: Example 15, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.48
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 mm at f/2.48, with a half field of 27.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.5 behind surface 23, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9299 | 3.2958 | 1.51633 / 64.14 | element 1 |
| 2 | -1272.8642 | 0.1295 | air |  |
| 3 | 32.6029 | 1.0878 | 1.713 / 53.87 | element 2 |
| 4 | 16.0461 | 4.7192 | air |  |
| 5 | -65.7812 | 0.9324 | 1.618 / 63.33 | element 3 |
| 6 | 17.4318 | 3.7953 | air |  |
| 7 | -47.5579 | 0.7252 | 1.8061 / 40.92 | element 4 |
| 8 | 78.198 | 1.322 | air |  |
| 9 | 43.2564 | 0.7915 | 1.76182 / 26.52 | element 5 |
| 10 | 20.2171 | 5.7093 | 1.8061 / 40.92 | element 6 |
| 11 | -31.5136 | 27.2754 | air |  |
| 12 | -14.4923 | 0.8029 | 1.713 / 53.87 | element 7 |
| 13 | -111.5868 | 1.119 | air |  |
| 14 | -45.4442 | 3.791 | 1.57501 / 41.5 | element 8 |
| 15 | -15.3715 | 4.6531 | air |  |
| 16 | -131.8496 | 3.8114 | 1.497 / 81.54 | element 9 |
| 17 | -19.662 | 0.1294 | air |  |
| 18 | -21.5083 | 0.8728 | 1.7552 / 27.51 | element 10 |
| 19 | -45.089 | 0.1295 | air |  |
| 20 | 54.5055 | 2.3731 | 1.618 / 63.33 | element 11 |
| 21 | -66.3736 | 1.0354 | air |  |
| 22 | -42.362 | 0.518 | 1.48749 / 70.23 | element 12 |
| 23 | 21.7869 | 1 | air |  |
| 24 | infinity | 6.8288 | air | stop |
| 25 | 41.5083 | 1.6191 | 1.8061 / 33.27 | element 13 |
| 26 | -62.9566 | 16.6479 | air |  |
| 27 | 27.1678 | 0.518 | 1.713 / 53.87 | element 14 |
| 28 | 17.4161 | 0.9496 | air |  |
| 29 | 37.2278 | 2.9872 | 1.497 / 81.54 | element 15 |
| 30 | -17.4902 | 1.0544 | air |  |
| 31 | -15.4182 | 0.5076 | 1.834 / 37.16 | element 16 |
| 32 | 28.143 | 0.1875 | air |  |
| 33 | 33.7712 | 2.868 | 1.497 / 81.54 | element 17 |
| 34 | -29.0679 | 0.0777 | air |  |
| 35 | 30.6653 | 3.9897 | 1.497 / 81.54 | element 18 |
| 36 | -18.8389 | 5.6778 | air |  |
| 37 | infinity | 30.172 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.777 | 1.50847 / 61.19 |  |
| 39 | infinity | 0.00289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.811 | mm | 0.0832 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 26.0938). The
  patent means something else, or the number was misread.
- The space after surface 11, 15, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
