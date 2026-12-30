# Zoom copying lens, 201 to 211 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-14
- source: US5278697A
- example: Embodiment 14, tables 27 and 28, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 8.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.64 and 1.414 times the size of the
original, by Minolta. Six lenses stand nearly symmetrically on both sides of the stop. The spaces
between them change a little when the magnification changes, and the whole lens moves; the paper and
the drum stay where they are. From the patent "Zoom lens system for use in copying apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number 8 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | focal length | half field (deg) | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.414 | 204.8 | 17 | 320.821 | 1.403 | 12.428 | 12.428 | 1.403 | 465.577 |
| 2 | -1 | 211.4 | 20 | 393.201 | 0.221 | 13.61 | 13.61 | 0.221 | 393.201 |
| 3 | -0.64 | 200.6 | 16 | 485.726 | 2.183 | 11.648 | 11.648 | 2.183 | 300.671 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -157.52 | 1.98 | 1.6545 / 33.9 |  |
| 2 | 403.3 | d2 | air |  |
| 3 | 72.53 | 6.9 | 1.6935 |  |
| 4 | -508.5 | 0.28 | air |  |
| 5 | 38.55 | 8.05 | 1.6200 / 36.3 |  |
| 6 | 29.96 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -29.96 | 8.05 | 1.6200 / 36.3 |  |
| 9 | -38.55 | 0.28 | air |  |
| 10 | 508.5 | 6.9 | 1.6935 / 50.3 |  |
| 11 | -72.53 | d11 | air |  |
| 12 | -403.3 | 1.98 | 1.6545 / 33.9 |  |
| 13 | 157.52 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 204.8 | mm | 0.51 | printed | table 28 |
| f_2 | focal length | position 2 | 211.4 | mm | 0.53 | printed | table 28 |
| f_3 | focal length | position 3 | 200.6 | mm | 0.5 | printed | table 28 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -172.9 | mm | 0.5 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 109.3 | mm | 0.4 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: d6 is printed as 12.248 at -1.414. Its mirror twin d7 is 12.428, and only this keeps the
  length of the lens constant.
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.01 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
