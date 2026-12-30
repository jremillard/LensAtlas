# Triplet, prior art, f = 10 mm, F/4

- lens: US6414802B1/table-6
- source: US6414802B1
- example: Table 6, prior art
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.0
- half_field_deg: 25.0
- wavelength_um: 0.58756
- reading: AI

## Description

A classical triplet that the patent uses for comparison.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the first wavelength, 587.56 nm. The number V is formed with the two other
  wavelengths, 480 and 643.8 nm, so it is not the usual Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.618229 | 1.51631 | 1.744000 / 55.02 | GLASS1 |
| 2 | 6.708656 | 0.357025 | air |  |
| 3 | -5.035902 | 0.186013 | 1.784700 / 32.42 | GLASS3 |
| 4 | 4.352446 | 0.241346 | air |  |
| 5 | 8.221513 | 0.602167 | 1.834000 / 45.88 | GLASS5 |
| 6 | -4.23601 | 0.081008 | air |  |
| 7 | infinity | 8.29984 | air | aperture stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.000005 | mm | 0.04 | printed | below the lens table |
| bf | back focal length |  | 8.29984 | mm | 0.0332 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
