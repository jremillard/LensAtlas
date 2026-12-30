# Zoom copying lens, 239 to 252 mm F/5.6, magnification 0.64 to 1.41

- lens: US4408841A/example
- source: US4408841A
- example: Example, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 5.6
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.64 and 1.41 times the size of the original,
by Asahi Kogaku (Pentax). The paper and the drum stay where they are: the lens moves, and one space
inside changes a little. Six lenses of the "split Dagor" kind, and behind them two weak lenses. From
the patent "Variable power lens system for copying".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 6.315 behind surface 5, the middle of the space.
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: 16.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | object distance | d10 | d14 |
|---|---|---|---|---|
| 1 | -0.64 | 585.228 | 21.41 | 322.341 |
| 2 | -1 | 468.288 | 5.3 | 455.38 |
| 3 | -1.41 | 386.658 | 14.72 | 527.592 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.078 | 7.49 | 1.69100 / 54.8 |  |
| 2 | 82 | 8.15 | 1.54072 / 47.2 |  |
| 3 | 41.5 | 4.56 | air |  |
| 4 | 64.838 | 10.62 | 1.65160 / 58.6 |  |
| 5 | 116.372 | 12.63 | air |  |
| 6 | -106.775 | 6.41 | 1.62041 / 60.3 |  |
| 7 | -56.405 | 3.64 | air |  |
| 8 | -40.196 | 8.83 | 1.60342 / 38.0 |  |
| 9 | -900 | 11.09 | 1.67790 / 55.3 |  |
| 10 | -52.2 | d10 | air |  |
| 11 | -85.349 | 8.84 | 1.74950 / 35.3 |  |
| 12 | -53.858 | 5.47 | air |  |
| 13 | -52.2 | 5 | 1.78590 / 44.2 |  |
| 14 | -112.397 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 238.884 | mm | 0.96 | printed | head of the table |
| f_2 | focal length | position 2 | 251.694 | mm | 1 | printed | head of the table |
| f_first | focal length of the first group, surfaces 1 to 10 |  | 168.68 | mm | 0.7 | printed | text, power 0.0059285 |
| f_second | focal length of the second group, surfaces 11 to 14 |  | -448.21 | mm | 1.8 | printed | text, power -0.0022311 |
| object_3 | distance from the paper to surface 1 | position 3 | 387.8 | mm | 1.5 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the ranges f = 238.884 to 251.694, M = -0.64 to -1.41 and d10 = 5.30 to 21.41
  side by side, but they do not belong together end by end. With d10 = 21.41 at M = -0.64 and d10 =
  5.30 at M = -1 the distance from paper to drum is the same within 0.01 mm (1021.7 mm), as it must
  be. So 251.694 is the focal length at M = -1.
- d10 at M = -1.41 is not printed. It is calculated here from the same distance of paper to drum.
  The distance of the paper is then 386.6 mm; the patent prints 387.8 mm.
- All object and image distances are calculated from the table and the magnification.
- The focal lengths of the table are 0.2 percent longer than the printed ones. The patent says that
  the index is for the F line, but the numbers are the usual ones at the d line. That would explain
  the difference.
- Aperture: the patent prints numerical apertures of 0.0544 to 0.0370. They follow from F/5.6 and
  are for the side of the picture.
- Stop: the text puts the stop diaphragm between the two positive meniscus lenses, surfaces 4 to
  7, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
