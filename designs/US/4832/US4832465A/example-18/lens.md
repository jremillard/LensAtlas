# Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42

- lens: US4832465A/example-18
- source: US4832465A
- example: Example 18, in text.md
- type: copying lens
- elements: 4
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

| position | magnification | object distance | d6 | d8 |
|---|---|---|---|---|
| 1 | -1.42 | 308.996 | 6.11 | 410.278 |
| 2 | -1 | 372.482 | 3 | 349.883 |
| 3 | -0.64 | 458.907 | 8.06 | 258.595 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.092 | 6.44 | 1.72916 / 54.7 |  |
| 2 | 120.718 | 2.48 | air |  |
| 3 | -738.498 | 1.8 | 1.58144 / 40.7 |  |
| 4 | 31.8 | 17.79 | air |  |
| 5 | 81.786 | 4.61 | 1.63950 / 53.2 |  |
| 6 | -117.211 | d6 | air |  |
| 7 | 197.585 | 2.11 | 1.53172 / 48.9 |  |
| 8 | 64.447 | d8 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 188.94 | mm | 0.57 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 6 |  | 100.14 | mm | 0.6 | printed | condition value f_I/f_M |
| f_second | focal length of the second group, surfaces 7 to 8 |  | -180.06 | mm | 1.44 | printed | condition value -f_II/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints 1.69350 for the index of the third lens. With it the focal length at
  1.00X is 158 mm instead of 188.9. With 1.63950 (two digits exchanged) the focal length, the
  printed ratios f_I/f_M and f_I,1/f_I,3 and the constant distance from original to copy are right.
- The patent prints the two ends of d6 beside the whole range of magnification. With d6 = 3 at a
  magnification of -1 and d6 = 8.06 at -0.64 the distance from original to copy is the same (760.6
  and 760.8 mm), as it must be. So the smaller value belongs to -1.00X, where the focal length f_M
  is printed.
- d6 at -1.42X is not printed. It is calculated here from the same distance of original to copy. All
  object and image distances are calculated from the table and the magnification.
- Field: the patent prints a full angle of 42 to 36 degrees for the zoom range.
- The patent calculated its values for the e line, so the focal lengths of this table, at the d
  line, are up to 0.1 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
