# Zoom copying lens, 168 to 190 mm F/8, magnification 0.5 to 2

- lens: US5278697A/embodiment-2
- source: US5278697A
- example: Embodiment 2, tables 3 and 4, in text.md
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
- F-number 8 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | focal length | half field (deg) | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -2 | 167.91 | 16.6 | 223.171 | 7.555 | 9.297 | 9.297 | 7.555 | 475.388 |
| 2 | -1 | 190.38 | 21.5 | 352.798 | 0.57 | 12.79 | 12.79 | 0.57 | 352.798 |
| 3 | -0.5 | 167.91 | 16.6 | 475.388 | 7.555 | 9.297 | 9.297 | 7.555 | 223.171 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -548.33 | 3 | 1.6129 / 37.0 |  |
| 2 | 171.7 | d2 | air |  |
| 3 | 40.98 | 6 | 1.6779 / 53.4 |  |
| 4 | 162.91 | 1.89 | air |  |
| 5 | 31.49 | 4.08 | 1.6545 / 33.9 |  |
| 6 | 23.5 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -23.5 | 4.08 | 1.6545 / 33.9 |  |
| 9 | -31.49 | 1.89 | air |  |
| 10 | -162.91 | 6 | 1.6779 / 53.4 |  |
| 11 | -40.98 | d11 | air |  |
| 12 | -171.7 | 3 | 1.6129 / 37.0 |  |
| 13 | 548.33 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 167.91 | mm | 0.42 | printed | table 4 |
| f_2 | focal length | position 2 | 190.38 | mm | 0.48 | printed | table 4 |
| f_3 | focal length | position 3 | 167.91 | mm | 0.42 | printed | table 4 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -213 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 120.1 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.05 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
