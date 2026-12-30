# Compact camera lens, 3 elements in 3 groups, stop behind, 25.6 mm, f/4.5

- lens: US5589989A/table-1
- source: US5589989A
- example: Table 1
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.57
- f_number: 4.5
- half_field_deg: 33.58
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle triplet for compact cameras. The diaphragm stands behind the glass, where it is
easy to build. From the patent "Compact objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4251 | 2.852 | 1.713 / 53.8 |  |
| 2 | 13.046 | 0.974 | air |  |
| 3 | -21.793 | 0.52 | 1.699 / 30.1 |  |
| 4 | 8.0817 | 0.533 | air |  |
| 5 | 15.453 | 1.862 | 1.786 / 44.2 |  |
| 6 | -15.453 | 1 | air |  |
| 7 | infinity | 19.68 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.57 | mm | 0.102 | printed | head of Table 1 |
| bf | distance from surface 6 to the image |  | 20.68 | mm | 0.0827 | printed | head of Table 1, "BF" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BF is counted from the last lens surface, so 1 mm of it lies in front of the diaphragm.
- f/4.5 is the largest aperture without vignetting, says the head of the table. The diaphragm has a
  diameter of 4.40 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
