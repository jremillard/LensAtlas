# Compact camera zoom, 40 to 60 mm, F/4.5, example 5

- lens: US4726668A/example-5
- source: US4726668A
- example: Example 5, in text.md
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

| position | d2 | d9 | focal length | F-number | half field (deg) | d11 |
|---|---|---|---|---|---|---|
| 1 | 1.92 | 25.26 | 40 | 4.5 | 28.4 | 5.25041 |
| 2 | 11.68 | 11.2 | 60 | 4.5 | 19.85 | 19.286786 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.81 | 5.16 | 1.6968 / 56.5 | element 1 |
| 2 | 105.18 | d2 | air |  |
| 3 | -24.06 | 2.99 | 1.7552 / 27.5 | element 2 |
| 4 | 50.47 | 2.06 | air |  |
| 5 | -28.66 | 2.02 | 1.6968 / 56.5 | element 3 |
| 6 | -17.82 | 1.15 | air |  |
| 7 | 26.95 | 4.36 | 1.84666 / 23.9 | element 4 |
| 8 | 29.63 | 1.71 | 1.51823 / 59 | element 5 |
| 9 | -38.99 | d9 | air | stop |
| 10 | -16.233 | 1.18 | 1.60311 / 60.7 | element 6 |
| 11 | -59.982 | d11 | air |  |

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
