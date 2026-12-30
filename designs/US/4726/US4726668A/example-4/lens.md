# Compact camera zoom, 40 to 60 mm, F/4.5, example 4

- lens: US4726668A/example-4
- source: US4726668A
- example: Example 4, in text.md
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
| 1 | 0.97 | 25.3 | 40 | 4.5 | 28.4 | 5.076901 |
| 2 | 10.7 | 11.2 | 60 | 4.5 | 19.85 | 19.259342 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.61 | 6.93 | 1.755 / 52.3 | element 1 |
| 2 | -140.19 | 1.1 | 1.84666 / 23.9 | element 2 |
| 3 | 106.68 | d3 | air |  |
| 4 | -54.72 | 1.5 | 1.7552 / 27.5 | element 3 |
| 5 | 853.7 | 1.1 | air |  |
| 6 | -19.43 | 6.26 | 1.7725 / 49.6 | element 4 |
| 7 | -20.99 | 1.55 | air |  |
| 8 | 42.47 | 0.71 | 1.6935 / 53.2 | element 5 |
| 9 | -136.78 | d9 | air | stop |
| 10 | -15.924 | 1.17 | 1.7725 / 49.6 | element 6 |
| 11 | -36.761 | d11 | air |  |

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
