# Small lens of a nine-lens camera, 3 elements, 49.9 mm

- lens: US9395516B2/table-3
- source: US9395516B2
- example: Table 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 12.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

One of nine equal small lenses of a camera by Nikon that takes nine pictures in different colors at
once. It stands behind a color filter with the stop. The patent shows it as the reference with three
lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5168 / 63.9 | filter |
| 2 | infinity | 0.3 | air |  |
| 3 | 8.2919 | 1.7 | 1.58913 / 61.2 | element 1 |
| 4 | -23.3125 | 0.01 | 1.6 | adhesive, element 2 |
| 5 | -23.3125 | 1.3 | 1.7432 / 49.3 | element 3 |
| 6 | 8.7081 | 1.8 | air |  |
| 7 | 35.2239 | 1.7 | 1.58913 / 61.2 | element 4 |
| 8 | -35.2239 | 43.22 | air |  |
| 9 | infinity | 0.7 | 1.5168 / 63.9 | cover glass |
| 10 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.7 | mm | 0.1 | printed | last thickness of Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The focal length of the table is 49.94 mm.
- Surface 4 is a layer of adhesive with the index 1.6. The patent prints no Abbe number for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
