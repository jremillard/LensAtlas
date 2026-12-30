# Compact camera zoom, 40 to 60 mm, F/4.5, example 2

- lens: US4726668A/example-2
- source: US4726668A
- example: Example 2, in text.md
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d4 | d10 | focal length | F-number | half field (deg) | d12 |
|---|---|---|---|---|---|---|
| 1 | 0.94 | 26.55 | 40 | 4.5 | 28.4 | 5.05669 |
| 2 | 10.7 | 12.47 | 60 | 4.5 | 19.85 | 19.116778 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.28 | 6.3 | 1.64 / 60.1 | element 1 |
| 2 | 2446.53 | 0.82 | air |  |
| 3 | -245.56 | 1.03 | 1.84666 / 23.9 | element 2 |
| 4 | 328.42 | d4 | air |  |
| 5 | -25.77 | 1.49 | 1.7552 / 27.5 | element 3 |
| 6 | 89.82 | 1.31 | air |  |
| 7 | -22.38 | 3.77 | 1.7725 / 49.6 | element 4 |
| 8 | -17.87 | 1.25 | air |  |
| 9 | 30.52 | 1.26 | 1.6935 / 53.2 | element 5 |
| 10 | -96.84 | d10 | air | stop |
| 11 | -14.03 | 1.12 | 1.6968 / 56.5 | element 6 |
| 12 | -31.502 | d12 | air |  |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
