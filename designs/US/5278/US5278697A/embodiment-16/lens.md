# Zoom copying lens, 201 to 212 mm F/5.6, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-16
- source: US5278697A
- example: Embodiment 16, tables 31 and 32, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 5.6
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
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | magnification | focal length | half field (deg) | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.414 | 205.2 | 17 | 311.872 | 2.057 | 16.16 | 16.16 | 2.057 | 457.039 |
| 2 | -1 | 212 | 20 | 384.493 | 0.617 | 17.597 | 17.597 | 0.617 | 384.493 |
| 3 | -0.64 | 200.9 | 16 | 477.225 | 3 | 15.214 | 15.214 | 3 | 291.731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.94 | 2 | 1.6545 / 33.9 |  |
| 2 | -543.81 | d2 | air |  |
| 3 | 136.57 | 8.23 | 1.6700 / 57.1 |  |
| 4 | -164.66 | 0.3 | air |  |
| 5 | 44.2 | 12.27 | 1.5814 / 40.8 |  |
| 6 | 35.47 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -35.47 | 12.27 | 1.5814 / 40.8 |  |
| 9 | -44.2 | 0.3 | air |  |
| 10 | 164.66 | 8.23 | 1.6700 / 57.1 |  |
| 11 | -136.57 | d11 | air |  |
| 12 | 543.81 | 2 | 1.6545 / 33.9 |  |
| 13 | 102.94 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205.2 | mm | 0.51 | printed | table 32 |
| f_2 | focal length | position 2 | 212 | mm | 0.53 | printed | table 32 |
| f_3 | focal length | position 3 | 200.9 | mm | 0.5 | printed | table 32 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -194.4 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 117.9 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.07 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
