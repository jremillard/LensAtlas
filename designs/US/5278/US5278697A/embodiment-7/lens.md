# Zoom copying lens, 203 to 230 mm F/7, magnification 0.5 to 2

- lens: US5278697A/embodiment-7
- source: US5278697A
- example: Embodiment 7, tables 13 and 14, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 7.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine that makes copies between 0.5 and 2 times the size of the original, by
Minolta. Six lenses stand nearly symmetrically on both sides of the stop. The spaces between them
change a little when the magnification changes, and the whole lens moves; the paper and the drum
stay where they are. From the patent "Zoom lens system for use in copying apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number 7 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | focal length | half field (deg) | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -2 | 203.13 | 13.83 | 263.766 | 6.934 | 12.669 | 6.88 | 6.934 | 568.291 |
| 2 | -1 | 230.21 | 18.05 | 418.897 | 1.145 | 12.669 | 12.669 | 1.145 | 418.897 |
| 3 | -0.5 | 203.13 | 13.83 | 568.291 | 6.934 | 12.669 | 6.88 | 6.934 | 263.766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -106.86 | 3.43 | 1.6129 / 37.0 |  |
| 2 | -1209.95 | d2 | air |  |
| 3 | 101.1 | 9.16 | 1.6910 / 54.8 |  |
| 4 | -211.17 | 8.07 | air |  |
| 5 | 50.3 | 9.59 | 1.6545 / 33.9 |  |
| 6 | 37.72 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -37.72 | 9.59 | 1.6545 / 33.9 |  |
| 9 | -50.3 | 8.07 | air |  |
| 10 | 211.17 | 9.16 | 1.6910 / 54.8 |  |
| 11 | -101.1 | d11 | air |  |
| 12 | 1209.95 | 3.43 | 1.6129 / 37.0 |  |
| 13 | 106.86 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203.13 | mm | 0.51 | printed | table 14 |
| f_2 | focal length | position 2 | 230.21 | mm | 0.58 | printed | table 14 |
| f_3 | focal length | position 3 | 203.13 | mm | 0.51 | printed | table 14 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -191.5 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 120.2 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: d2 is printed as 6.984 at -2.000. d11 and both values at -0.500 are 6.934.
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.05 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
