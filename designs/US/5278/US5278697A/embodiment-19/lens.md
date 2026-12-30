# Zoom copying lens, 177 to 200 mm F/8, magnification 0.5 to 2

- lens: US5278697A/embodiment-19
- source: US5278697A
- example: Embodiment 19, tables 37 and 38, in text.md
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
| 1 | -2 | 177.1 | 16 | 237.768 | 6.337 | 8.615 | 8.615 | 6.337 | 503.109 |
| 2 | -1 | 200.3 | 21 | 370.401 | 2.729 | 12.223 | 12.223 | 2.729 | 370.401 |
| 3 | -0.5 | 177.1 | 16 | 503.109 | 6.337 | 8.615 | 8.615 | 6.337 | 237.768 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.54 | 3 | 1.5955 / 39.2 |  |
| 2 | -5204.81 | d2 | air |  |
| 3 | 107.42 | 9 | 1.6031 / 60.7 |  |
| 4 | -110.93 | 0.3 | air |  |
| 5 | 36.8 | 7.98 | 1.6200 / 36.3 |  |
| 6 | 30.41 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -30.41 | 7.98 | 1.6200 / 36.3 |  |
| 9 | -36.8 | 0.3 | air |  |
| 10 | 110.93 | 9 | 1.6031 / 60.7 |  |
| 11 | -107.42 | d11 | air |  |
| 12 | 5204.81 | 3 | 1.5955 / 39.2 |  |
| 13 | 81.54 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 177.1 | mm | 0.44 | printed | table 38 |
| f_2 | focal length | position 2 | 200.3 | mm | 0.5 | printed | table 38 |
| f_3 | focal length | position 3 | 177.1 | mm | 0.44 | printed | table 38 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -139 | mm | 0.4 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 98.1 | mm | 0.4 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.07 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
