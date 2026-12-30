# Zoom copying lens, 201 to 212 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-10
- source: US5278697A
- example: Embodiment 10, tables 19 and 20, in text.md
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
| 1 | -1.414 | 205.7 | 23 | 304.726 | 3.657 | 14.632 | 14.632 | 3.657 | 450.111 |
| 2 | -1 | 212.4 | 26 | 378.274 | 1.947 | 15.487 | 15.487 | 1.947 | 378.274 |
| 3 | -0.64 | 201.4 | 22 | 469.745 | 4.789 | 14.066 | 14.066 | 4.789 | 283.959 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -115.81 | 3 | 1.6545 / 33.9 |  |
| 2 | -799.72 | d2 | air |  |
| 3 | 128.57 | 20 | 1.6700 / 57.1 |  |
| 4 | -184.46 | 0.3 | air |  |
| 5 | 49.32 | 13.62 | 1.5814 / 40.8 |  |
| 6 | 38.28 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -38.28 | 13.62 | 1.5814 / 40.8 |  |
| 9 | -49.32 | 0.3 | air |  |
| 10 | 184.46 | 20 | 1.6700 / 57.1 |  |
| 11 | -128.57 | d11 | air |  |
| 12 | 799.72 | 3 | 1.6545 / 33.9 |  |
| 13 | 115.81 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205.7 | mm | 0.51 | printed | table 20 |
| f_2 | focal length | position 2 | 212.4 | mm | 0.53 | printed | table 20 |
| f_3 | focal length | position 3 | 201.4 | mm | 0.5 | printed | table 20 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -207.3 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 124.9 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.00 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
