# Zoom copying lens, 190 to 200 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-4
- source: US5278697A
- example: Embodiment 4, tables 7 and 8, in text.md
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
| 1 | -1.414 | 193.84 | 24.2 | 301.014 | 1.914 | 11.884 | 11.884 | 1.914 | 437.998 |
| 2 | -1 | 200.05 | 27.7 | 370.165 | 0.584 | 12.549 | 12.549 | 0.584 | 370.165 |
| 3 | -0.64 | 189.89 | 23.3 | 456.633 | 2.796 | 11.443 | 11.443 | 2.796 | 281.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -244.38 | 2.56 | 1.6129 / 37.0 |  |
| 2 | 197.07 | d2 | air |  |
| 3 | 51.53 | 7.17 | 1.6779 / 53.4 |  |
| 4 | 572.49 | 2.54 | air |  |
| 5 | 33.47 | 5.16 | 1.6545 / 33.9 |  |
| 6 | 25.89 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -25.89 | 5.16 | 1.6545 / 33.9 |  |
| 9 | -33.47 | 2.54 | air |  |
| 10 | -572.49 | 7.17 | 1.6779 / 53.4 |  |
| 11 | -51.53 | d11 | air |  |
| 12 | -197.07 | 2.56 | 1.6129 / 37.0 |  |
| 13 | 244.38 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 193.84 | mm | 0.48 | printed | table 8 |
| f_2 | focal length | position 2 | 200.05 | mm | 0.5 | printed | table 8 |
| f_3 | focal length | position 3 | 189.89 | mm | 0.47 | printed | table 8 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -177.6 | mm | 0.5 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 109 | mm | 0.4 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.01 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
