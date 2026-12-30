# Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42

- lens: US4832465A/example-1
- source: US4832465A
- example: Example 1, in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 6.7
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.64 and 1.42 times the size of the original,
by Asahi Kogaku (Pentax). The paper and the drum stay where they are; the lens moves, and the space
between its strong positive front group and its weak negative rear group changes a little. From the
patent "Zoom lens for use in copying".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 6.7 (focal length divided by entrance pupil diameter).
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | object distance | d8 | d10 |
|---|---|---|---|---|
| 1 | -1.42 | 308.599 | 12.32 | 406.433 |
| 2 | -1 | 370.705 | 2.97 | 353.665 |
| 3 | -0.64 | 458.579 | 18.28 | 250.642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.48 | 6.34 | 1.65160 / 58.5 |  |
| 2 | 109.595 | 5.92 | air |  |
| 3 | -161.46 | 1.8 | 1.59551 / 39.2 |  |
| 4 | 41.677 | 7.46 | air |  |
| 5 | 156.204 | 2 | 1.54072 / 47.2 |  |
| 6 | 61.892 | 1 | air |  |
| 7 | 65.777 | 5.17 | 1.71300 / 53.8 |  |
| 8 | -92.718 | d8 | air |  |
| 9 | 258.656 | 2 | 1.48749 / 70.1 |  |
| 10 | 110.901 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 188.749 | mm | 0.57 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 8 |  | 133.82 | mm | 0.8 | printed | condition value f_I/f_M |
| f_second | focal length of the second group, surfaces 9 to 10 |  | -398.64 | mm | 3.19 | printed | condition value -f_II/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the two ends of d8 beside the whole range of magnification. With d8 = 2.97 at a
  magnification of -1 and d8 = 18.28 at -0.64 the distance from original to copy is the same (759.0
  and 759.2 mm), as it must be. So the smaller value belongs to -1.00X, where the focal length f_M
  is printed.
- d8 at -1.42X is not printed. It is calculated here from the same distance of original to copy. All
  object and image distances are calculated from the table and the magnification.
- Field: the patent prints a full angle of 42 to 36 degrees for the zoom range.
- The patent calculated its values for the e line, so the focal lengths of this table, at the d
  line, are up to 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
