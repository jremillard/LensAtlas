# Zoom copying lens, 168 to 190 mm F/8, magnification 0.5 to 2

- lens: US5278697A/embodiment-3
- source: US5278697A
- example: Embodiment 3, tables 5 and 6, in text.md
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
| 1 | -2 | 168.1 | 16.6 | 223.475 | 6.696 | 9.727 | 9.727 | 6.696 | 475.677 |
| 2 | -1 | 190.47 | 21.5 | 352.64 | 0.57 | 12.79 | 12.79 | 0.57 | 352.64 |
| 3 | -0.5 | 168.1 | 16.6 | 475.677 | 6.696 | 9.727 | 9.727 | 6.696 | 223.475 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -420.13 | 3 | 1.6129 / 37.0 |  |
| 2 | 165.29 | d2 | air |  |
| 3 | 41.23 | 6 | 1.6779 / 53.4 |  |
| 4 | 181.25 | 1.89 | air |  |
| 5 | 30.51 | 4.08 | 1.6545 / 33.9 |  |
| 6 | 23.05 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -23.05 | 4.08 | 1.6545 / 33.9 |  |
| 9 | -30.51 | 1.89 | air |  |
| 10 | -181.25 | 6 | 1.6779 / 53.4 |  |
| 11 | -41.23 | d11 | air |  |
| 12 | -165.29 | 3 | 1.6129 / 37.0 |  |
| 13 | 420.13 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 168.1 | mm | 0.42 | printed | table 6 |
| f_2 | focal length | position 2 | 190.47 | mm | 0.48 | printed | table 6 |
| f_3 | focal length | position 3 | 168.1 | mm | 0.42 | printed | table 6 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -193.1 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 113.1 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints 4.80 for d5. Its mirror twin d9 is 4.08, and with 4.08 the focal
  lengths and the constant distance from original to copy are right.
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.00 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
