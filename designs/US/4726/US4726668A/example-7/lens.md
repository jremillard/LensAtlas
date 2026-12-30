# Compact camera zoom, 40 to 70 mm, F/4.5, example 7

- lens: US4726668A/example-7
- source: US4726668A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 70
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
| 1 | 0.94 | 25.93 | 40 | 4.5 | 28.4 | 5.630436 |
| 2 | 12.98 | 10.66 | 70 | 4.5 | 17.15 | 20.92063 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.88 | 6.83 | 1.755 / 52.3 | element 1 |
| 2 | -162.44 | 0.96 | 1.84666 / 23.9 | element 2 |
| 3 | 133.52 | d3 | air |  |
| 4 | -28.47 | 3.18 | 1.7552 / 27.5 | element 3 |
| 5 | -113.09 | 0.73 | air |  |
| 6 | -24.69 | 6.19 | 1.7725 / 49.6 | element 4 |
| 7 | -22.95 | 0.55 | air |  |
| 8 | 69.06 | 1.44 | 1.6935 / 53.2 | element 5 |
| 9 | -60.97 | d9 | air | stop |
| 10 | -16.69 | 1.18 | 1.7725 / 49.6 | element 6 |
| 11 | -61.46 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | table |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm just behind the second lens unit, without a distance. The last
  surface of that unit is used.
- Misprint: the patent prints the focal length 60.0 for the long end. The table gives 70.0, and so
  does the printed field (17.15 degrees with the picture height of 21.6 mm of the other positions).
  70.0 is used. The table gives 41.7 instead of 40 at the short end and 69.2 at the long end. No
  single wrong digit explains this; the picture stays in place in both positions, so the table is
  taken as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_2` (calculated 41.7067 and 69.2033): the reason is given in the
  notes above.
