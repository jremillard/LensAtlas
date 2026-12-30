# Zoom copying lens, 188 to 214 mm F/8, magnification 0.5 to 2

- lens: US5278697A/embodiment-20
- source: US5278697A
- example: Embodiment 20, tables 39 and 40, in text.md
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
| 1 | -2 | 188.2 | 15 | 245.829 | 7.073 | 9.973 | 9.973 | 7.073 | 527.793 |
| 2 | -1 | 213.7 | 19 | 386.8 | 1.166 | 15.88 | 15.88 | 1.166 | 386.8 |
| 3 | -0.5 | 188.2 | 15 | 527.793 | 7.073 | 9.973 | 9.973 | 7.073 | 245.829 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.66 | 3 | 1.7006 / 30.1 |  |
| 2 | -1273.06 | d2 | air |  |
| 3 | 114.67 | 16 | 1.7130 / 53.9 |  |
| 4 | -234.56 | 0.3 | air |  |
| 5 | 45.1 | 10 | 1.7170 / 47.9 |  |
| 6 | 36.24 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.24 | 10 | 1.7170 / 47.9 |  |
| 9 | -45.1 | 0.3 | air |  |
| 10 | 234.56 | 16 | 1.7130 / 53.9 |  |
| 11 | -114.67 | d11 | air |  |
| 12 | 1273.06 | 3 | 1.7006 / 30.1 |  |
| 13 | 125.66 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.2 | mm | 0.47 | printed | table 40 |
| f_2 | focal length | position 2 | 213.7 | mm | 0.53 | printed | table 40 |
| f_3 | focal length | position 3 | 188.2 | mm | 0.47 | printed | table 40 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -199.2 | mm | 0.6 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 122 | mm | 0.5 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.02 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
