# Camera lens, 4 elements, 1 mm, f/4.818

- lens: US4930861A/example-6
- source: US4930861A
- example: Example 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.818
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Television camera for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/4.818.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 19.0453 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, real image height in mm, in y: 0.115.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0114 | air | stop |
| 2 | infinity | 0.0381 | 1.51633 / 64.15 |  |
| 3 | infinity | 0.6929 | air |  |
| 4 | 1.6393 | 0.1425 | 1.717 / 47.94 | element 1 |
| 5 | -0.4835 | 0.0754 | air |  |
| 6 | -0.3702 | 0.0628 | 1.6727 / 32.1 | element 2 |
| 7 | 0.5041 | 0.0911 | air |  |
| 8 | 1.2477 | 0.1143 | 1.51633 / 64.15 | element 3 |
| 9 | 0.9839 | 0.1143 | 1.6968 / 55.52 | element 4 |
| 10 | -0.5376 | 0.1904 | air |  |
| 11 | infinity | 0.0609 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.733407 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and field: the patent prints the object distance OB = -19.0453 mm and the image height IH =
  0.115 mm.
- This is the lens of a television camera that looks into the eyepiece of a fiberscope. The patent
  gives it some aberration on purpose, against the pattern of the fibers.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
