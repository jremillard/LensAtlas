# Compact camera zoom, 40 to 60 mm, F/4.5, example 1

- lens: US4726668A/example-1
- source: US4726668A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very short zoom lens for compact 35 mm cameras, by Canon. Front and rear part move together, the
middle part with the diaphragm stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d3 | d9 | focal length | F-number | half field (deg) | d11 |
|---|---|---|---|---|---|---|
| 1 | 0.94 | 25.17 | 40 | 4.5 | 28.4 | 5.09799 |
| 2 | 10.7 | 11.09 | 60 | 4.5 | 19.85 | 19.172892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.02 | 6.61 | 1.755 / 52.3 | element 1 |
| 2 | -188.79 | 0.88 | 1.84666 / 23.9 | element 2 |
| 3 | 113.33 | d3 | air |  |
| 4 | -46.03 | 1.49 | 1.7552 / 27.5 | element 3 |
| 5 | 409.48 | 1.36 | air |  |
| 6 | -19.36 | 5.1 | 1.7725 / 49.6 | element 4 |
| 7 | -20.98 | 1.98 | air |  |
| 8 | 43.71 | 2.22 | 1.6935 / 53.2 | element 5 |
| 9 | -74.73 | d9 | air | stop |
| 10 | -16.442 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | -39.541 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | table |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm just behind the second lens unit, without a distance. The last
  surface of that unit is used.
- Misprint: the patent prints 10.09 for the space 9 at the long end. 11.09 is used. Only then the
  focal length is 60 and the picture stays in place while the middle part stands still.
- The table was read by an AI from the text of the patent and traced before it was taken.
