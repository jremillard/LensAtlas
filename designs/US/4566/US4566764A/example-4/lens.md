# Camera lens, 9 elements, 100 mm, f/2

- lens: US4566764A/example-4
- source: US4566764A
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 42.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.988 | 13.866 | 1.58913 / 61 | element 1 |
| 2 | 757.984 | 0.407 | air |  |
| 3 | 115.437 | 6.514 | 1.69895 / 30.1 | element 2 |
| 4 | 47.643 | 21.658 | air |  |
| 5 | 414.827 | 11.195 | 1.48749 / 70.1 | element 3 |
| 6 | 68.735 | 18.197 | air |  |
| 7 | 145.876 | 42.746 | 1.80518 / 25.4 | element 4 |
| 8 | -260.739 | 12.091 | air |  |
| 9 | -149.613 | 38.675 | 1.7495 / 35.3 | element 5 |
| 10 | -93.185 | 0.814 | air |  |
| 11 | 676.625 | 31.795 | 1.62041 / 60.3 | element 6 |
| 12 | -79.535 | 6.107 | 1.80518 / 25.4 | element 7 |
| 13 | 180.516 | 5.822 | air |  |
| 14 | -33892.296 | 13.434 | 1.691 / 54.8 | element 8 |
| 15 | -114.652 | 0.814 | air |  |
| 16 | 762.03 | 12.213 | 1.691 / 54.8 | element 9 |
| 17 | -370.144 | 149.090509 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.49 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 149.091). The
  patent means something else, or the number was misread.
