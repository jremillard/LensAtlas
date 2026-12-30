# Zoom copying lens, 201 to 212 mm F/6.3, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-18
- source: US5278697A
- example: Embodiment 18, tables 35 and 36, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 6.3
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
- F-number 6.3 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | focal length | half field (deg) | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.414 | 205.2 | 17 | 310.682 | 2.023 | 16.191 | 16.191 | 2.023 | 455.562 |
| 2 | -1 | 212 | 20 | 383.12 | 0.538 | 17.676 | 17.676 | 0.538 | 383.12 |
| 3 | -0.64 | 200.9 | 16 | 475.676 | 3 | 15.214 | 15.214 | 3 | 290.577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.25 | 2 | 1.6545 / 33.9 |  |
| 2 | -722.05 | d2 | air |  |
| 3 | 129.63 | 8.23 | 1.6700 / 57.1 |  |
| 4 | -180.06 | 0.3 | air |  |
| 5 | 42.48 | 12.27 | 1.5814 / 40.8 |  |
| 6 | 34.04 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -34.04 | 12.27 | 1.5814 / 40.8 |  |
| 9 | -42.48 | 0.3 | air |  |
| 10 | 180.06 | 8.23 | 1.6700 / 57.1 |  |
| 11 | -129.63 | d11 | air |  |
| 12 | 722.05 | 2 | 1.6545 / 33.9 |  |
| 13 | 110.25 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205.2 | mm | 0.51 | printed | table 36 |
| f_2 | focal length | position 2 | 212 | mm | 0.53 | printed | table 36 |
| f_3 | focal length | position 3 | 200.9 | mm | 0.5 | printed | table 36 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -199.1 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 118.7 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.01 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
