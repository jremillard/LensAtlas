# Zoom copying lens, 180 to 190 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-1
- source: US5278697A
- example: Embodiment 1, tables 1 and 2, in text.md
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
| 1 | -1.414 | 184.16 | 18.6 | 286.386 | 2.42 | 11.865 | 11.865 | 2.42 | 416.707 |
| 2 | -1 | 190.14 | 21.5 | 352.478 | 0.57 | 12.79 | 12.79 | 0.57 | 352.478 |
| 3 | -0.64 | 180.35 | 18 | 434.221 | 3.642 | 11.254 | 11.254 | 3.642 | 267.643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -598.77 | 2.5 | 1.6129 / 37.0 |  |
| 2 | 177.46 | d2 | air |  |
| 3 | 40.74 | 6 | 1.6779 / 53.4 |  |
| 4 | 155.61 | 1.89 | air |  |
| 5 | 31.92 | 4.08 | 1.6545 / 33.9 |  |
| 6 | 23.65 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -23.65 | 4.08 | 1.6545 / 33.9 |  |
| 9 | -31.92 | 1.89 | air |  |
| 10 | -155.61 | 6 | 1.6779 / 53.4 |  |
| 11 | -40.74 | d11 | air |  |
| 12 | -177.46 | 2.5 | 1.6129 / 37.0 |  |
| 13 | 598.77 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 184.16 | mm | 0.46 | printed | table 2 |
| f_2 | focal length | position 2 | 190.14 | mm | 0.48 | printed | table 2 |
| f_3 | focal length | position 3 | 180.35 | mm | 0.45 | printed | table 2 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -223 | mm | 0.7 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 123.2 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints 4.80 for d5. Its mirror twin d9 is 4.08, and with 4.08 the focal
  lengths and the constant distance from original to copy are right.
- Misprints in the second table: 109.14 for the focal length at -1.000 and 189.35 at -0.640 (the
  head of the first table has 190.143 and 180.353), and 8.642 for d11 at -0.640 (d2, its mirror
  twin, is 3.642).
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.02 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
