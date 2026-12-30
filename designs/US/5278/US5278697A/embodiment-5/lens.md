# Zoom copying lens, 185 to 195 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-5
- source: US5278697A
- example: Embodiment 5, tables 9 and 10, in text.md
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
| 1 | -1.414 | 189.13 | 24.7 | 294.623 | 1.801 | 11.829 | 11.829 | 1.801 | 428.281 |
| 2 | -1 | 195.17 | 28.3 | 362.061 | 0.57 | 12.444 | 12.444 | 0.57 | 362.061 |
| 3 | -0.64 | 185.29 | 23.9 | 446.498 | 2.617 | 11.421 | 11.421 | 2.617 | 275.593 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -278.19 | 2.5 | 1.6129 / 37.0 |  |
| 2 | 163.24 | d2 | air |  |
| 3 | 50.01 | 7 | 1.6779 / 53.4 |  |
| 4 | 501.25 | 1.57 | air |  |
| 5 | 31.6 | 5.04 | 1.6545 / 33.9 |  |
| 6 | 24.83 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -24.83 | 5.04 | 1.6545 / 33.9 |  |
| 9 | -31.6 | 1.57 | air |  |
| 10 | -501.25 | 7 | 1.6779 / 53.4 |  |
| 11 | -50.01 | d11 | air |  |
| 12 | -163.24 | 2.5 | 1.6129 / 37.0 |  |
| 13 | 278.19 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 189.13 | mm | 0.47 | printed | table 10 |
| f_2 | focal length | position 2 | 195.17 | mm | 0.49 | printed | table 10 |
| f_3 | focal length | position 3 | 185.29 | mm | 0.46 | printed | table 10 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -167.5 | mm | 0.5 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 104.4 | mm | 0.4 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the half angle at -0.640 is printed as 28.9 degrees. With 23.9 the size of the original
  on the paper agrees with the other two positions within 0.2 percent.
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.02 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
