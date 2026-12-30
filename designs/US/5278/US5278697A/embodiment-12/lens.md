# Zoom copying lens, 200 to 211 mm F/8, magnification 0.64 to 1.414

- lens: US5278697A/embodiment-12
- source: US5278697A
- example: Embodiment 12, tables 23 and 24, in text.md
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
| 1 | -1.414 | 204.4 | 17 | 316.032 | 2.074 | 14.097 | 14.097 | 2.074 | 460.315 |
| 2 | -1 | 211 | 20 | 388.163 | 1.055 | 15.116 | 15.116 | 1.055 | 388.163 |
| 3 | -0.64 | 200.3 | 16 | 480.413 | 2.748 | 13.423 | 13.423 | 2.748 | 295.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.35 | 2 | 1.5955 / 39.2 |  |
| 2 | 2354.33 | d2 | air |  |
| 3 | 103.2 | 9.95 | 1.6031 / 60.7 |  |
| 4 | -135.13 | 0.3 | air |  |
| 5 | 34.22 | 7.98 | 1.6545 / 33.9 |  |
| 6 | 28.62 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -28.62 | 7.98 | 1.6545 / 33.9 |  |
| 9 | -34.22 | 0.3 | air |  |
| 10 | 135.13 | 9.95 | 1.6031 / 60.7 |  |
| 11 | -103.2 | d11 | air |  |
| 12 | -2354.33 | 2 | 1.5955 / 39.2 |  |
| 13 | 95.35 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 204.4 | mm | 0.51 | printed | table 24 |
| f_2 | focal length | position 2 | 211 | mm | 0.53 | printed | table 24 |
| f_3 | focal length | position 3 | 200.3 | mm | 0.5 | printed | table 24 |
| f_first | focal length of the first lens, surfaces 1 and 2 |  | -153.8 | mm | 0.5 | printed | condition value f_1/f_M |
| f_front | focal length of the second unit, surfaces 3 to 6 |  | 103.2 | mm | 0.4 | printed | condition value f_2/f_M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: d2 and d11 are printed as 1.005 at -1.000. The length of the lens does not change when
  it zooms, so d2 + d6 must be 16.171 as at the other positions. That gives 1.055, and then the
  distance from original to copy is constant too.
- The distances of original and copy are not printed. They are calculated from the table and the
  magnification. Their sum with the length of the lens is the same at all three positions within
  0.03 mm, as it must be in a copying machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
