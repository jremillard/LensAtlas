# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/table-1
- source: US5519537A
- example: Table 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 21.41
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
field of 21.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.24137 | 3.4 | 1.620408 / 60.34 | element 1 |
| 2 | 57.31088 | 52.87 | air |  |
| 3 | 91.21153 | 8.62 | 1.639803 / 34.57 | element 2 |
| 4 | -159.3889 | 17.23 | air |  |
| 5 | infinity | 6.64 | air | stop |
| 6 | -64.05894 | 21 | 1.784715 / 25.7 | element 3 |
| 7 | 209.0074 | 4.45 | air |  |
| 8 | -118.9392 | 6.06 | 1.620408 / 60.34 | element 4 |
| 9 | -68.32664 | 0.3 | air |  |
| 10 | 927.46606 | 9.43 | 1.677901 / 55.52 | element 5 |
| 11 | -78.03363 | 202.895575 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Table 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -120.31 | mm | 0.962 | printed | lens table of Table 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 91.29 | mm | 0.73 | printed | lens table of Table 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 590.4 | mm | 4.72 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 206.99 | mm | 0.828 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -60.4392), `bf` (calculated 202.896). The patent means something else, or the number was misread.
