# Camera lens, 3 elements, 36 mm, f/3.5

- lens: US4900141A/table-1
- source: US4900141A
- example: Table 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.5
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Rear conversion lens". It has 3 elements with
spherical surfaces only. The focal length is 36 mm at f/3.5, with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.07 | 5.1 | 1.79668 / 45.42 | element 1 |
| 2 | 29.01 | 1.01 | air |  |
| 3 | -39.67 | 1.4 | 1.72825 / 28.34 | element 2 |
| 4 | 13.74 | 1.8 | air |  |
| 5 | 35 | 2.9 | 1.80218 / 44.74 | element 3 |
| 6 | -24.2 | 28.715975 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 28.716 | mm | 0.05 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the camera lens (main lens) to which the rear converters of the other tables are attached.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
