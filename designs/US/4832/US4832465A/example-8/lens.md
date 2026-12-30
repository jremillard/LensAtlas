# Zoom copying lens, 188 mm F/6.7, magnification 0.64 to 1.42

- lens: US4832465A/example-8
- source: US4832465A
- example: Example 8, in text.md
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

| position | magnification | object distance | d6 | d10 |
|---|---|---|---|---|
| 1 | -1.42 | 311.478 | 11.36 | 392.722 |
| 2 | -1 | 373.764 | 3 | 338.793 |
| 3 | -0.64 | 459.975 | 16.65 | 239.157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.371 | 9.06 | 1.70000 / 47.3 |  |
| 2 | 122.344 | 3.87 | air |  |
| 3 | -166.426 | 2 | 1.64769 / 33.8 |  |
| 4 | 42.272 | 13.17 | air |  |
| 5 | 136.773 | 5.25 | 1.65844 / 50.9 |  |
| 6 | -80.755 | d6 | air |  |
| 7 | 368.379 | 5.64 | 1.64769 / 33.8 |  |
| 8 | -103.379 | 2.66 | air |  |
| 9 | -89.348 | 1.5 | 1.62004 / 36.3 |  |
| 10 | 145.566 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 187.767 | mm | 0.56 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 6 |  | 132.94 | mm | 0.8 | printed | condition value f_I/f_M |
| f_second | focal length of the second group, surfaces 7 to 10 |  | -342.49 | mm | 2.74 | printed | condition value -f_II/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints 140.566 for r10. With it the focal length at 1.00X is 192.1 mm instead
  of 187.8, and the distance from original to copy changes by 2.7 mm when zooming. With 145.566 the
  focal lengths of the lens and of the second group and the distance are all right.
- The patent prints the two ends of d6 beside the whole range of magnification. With d6 = 3 at a
  magnification of -1 and d6 = 16.65 at -0.64 the distance from original to copy is the same (758.7
  and 758.9 mm), as it must be. So the smaller value belongs to -1.00X, where the focal length f_M
  is printed.
- d6 at -1.42X is not printed. It is calculated here from the same distance of original to copy. All
  object and image distances are calculated from the table and the magnification.
- Field: the patent prints a full angle of 42 to 36 degrees for the zoom range.
- The patent calculated its values for the e line, so the focal lengths of this table, at the d
  line, are up to 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
