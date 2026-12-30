# Zoom copying lens, 202 to 213 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-11
- source: US5278697A
- example: Embodiment 11, tables 21 and 22, in text.md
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
| 1 | -1.414 | 206.1 | 23 | 307.522 | 3.267 | 15.799 | 15.799 | 3.267 | 453.168 |
| 2 | -1 | 213 | 26 | 381.501 | 0.96 | 16.952 | 16.952 | 0.96 | 381.501 |
| 3 | -0.64 | 201.7 | 22 | 472.612 | 4.789 | 15.038 | 15.038 | 4.789 | 286.562 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -197.13 | 3 | 1.7006 / 30.1 |  |
| 2 | 2640.89 | d2 | air |  |
| 3 | 93.15 | 13 | 1.7130 / 53.9 |  |
| 4 | -877.39 | 0.3 | air |  |
| 5 | 48.26 | 12 | 1.5814 / 40.8 |  |
| 6 | 36.55 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.55 | 12 | 1.5814 / 40.8 |  |
| 9 | -48.26 | 0.3 | air |  |
| 10 | 877.39 | 13 | 1.7130 / 53.9 |  |
| 11 | -93.15 | d11 | air |  |
| 12 | -2640.89 | 3 | 1.7006 / 30.1 |  |
| 13 | 197.13 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 206.1 | mm | 0.52 | printed | table 22 |
| f_2 | focal length | position 2 | 213 | mm | 0.53 | printed | table 22 |
| f_3 | focal length | position 3 | 201.7 | mm | 0.5 | printed | table 22 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -261.8 | mm | 0.8 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 139.3 | mm | 0.6 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.01 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
