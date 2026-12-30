# Compact camera lens, 4 elements in 3 groups, stop behind, 25.6 mm, f/3.5

- lens: US5589989A/table-2
- source: US5589989A
- example: Table 2
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.56
- f_number: 3.5
- half_field_deg: 33.58
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle triplet for compact cameras, its last part cemented from two glasses. The
diaphragm stands behind the glass, where it is easy to build. From the patent "Compact objective
lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0294 | 2.5 | 1.734 / 51.8 |  |
| 2 | 15.8029 | 1.102 | air |  |
| 3 | -31.7598 | 0.668 | 1.689 / 31.2 |  |
| 4 | 8.1838 | 0.577 | air |  |
| 5 | 15.868 | 2.565 | 1.788 / 47.5 |  |
| 6 | -9.9286 | 0.85 | 1.569 / 56.1 |  |
| 7 | -31.46 | 1 | air |  |
| 8 | infinity | 19.31 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.56 | mm | 0.102 | printed | head of Table 2 |
| bf | distance from surface 7 to the image |  | 20.31 | mm | 0.0812 | printed | head of Table 2, "BF" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- BF is counted from the last lens surface, so 1 mm of it lies in front of the diaphragm.
- The table says that at f/3.5 the hole at surface 7, 5.91 mm wide, is the stop, and the diaphragm
  only cuts stray light. For smaller apertures the diaphragm is the stop. It is used here at all
  apertures.
- The table was read by an AI from the text of the patent and traced before it was taken.
