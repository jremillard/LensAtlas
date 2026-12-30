# Zoom lens inside an infrared zoom lens, 15.6 to 45.6 mm

- lens: US6870690B1/table-2b
- source: US6870690B1
- example: Tables 2B and 4B, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 15.6 to 45.6
- wavelength_um: 0.5876
- reading: AI

## Description

The half for visible light of a zoom lens for two kinds of light. It sits in the middle of an
infrared zoom lens. Three positions are zoom settings for a far object, the fourth is for an object
at 600 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The table is in inches; all lengths were multiplied
  by 25.4.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d4 | d7 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | infinity | 1 | 1.893 | 17.95646 | 5 | 15.37 |
| 2 | infinity | 1 | 12.15629 | 11.89784 | 8.2 | 8.93 |
| 3 | infinity | 1 | 17.84855 | 2 | 12 | 5.237 |
| 4 | 600 | 4.59219 | 17.84855 | 2 | 15 | 5.237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.222 | 1 | 1.62004/36.37 |  |
| 2 | 12.50572 | 5 | 1.5168/64.17 |  |
| 3 | -100.61852 | d3 | air |  |
| 4 | infinity | d4 | air | plane without glass |
| 5 | -18.59648 | 1.4 | 1.80518/25.43 |  |
| 6 | -8.66393 | 1 | 1.6779/55.2 |  |
| 7 | 16.85901 | d7 | air |  |
| 8 | 24.98206 | 1 | 1.744/44.72 | stop of positions 1 and 2 |
| 9 | 8.65542 | 4 | 1.61272/58.63 |  |
| 10 | -69.8486 | 4.95054 | air |  |
| 11 | infinity | 0 | air |  |
| 12 | 42.76042 | 2 | 1.84666/23.83 |  |
| 13 | 14.96671 | 1.24397 | air |  |
| 14 | 18.30312 | 4 | 1.6779/55.2 |  |
| 15 | -17.88973 | 4 | air |  |
| 16 | infinity | 21 | air | flat mirror, drawn straight |

Materials are index / Abbe number, from the catalog by the printed glass names.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | paraxial image behind the last surface | position 1 | 21 | mm | 0.3 | printed | Table 2B, in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 21 | mm | 0.3 | printed | Table 2B, in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 21 | mm | 0.3 | printed | Table 2B, in text.md |
| image_4 | paraxial image behind the last surface | position 4 | 21 | mm | 0.3 | printed | Table 2B, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In positions 3 and 4 the patent has the stop at surface 5.
- The patent calls the printed apertures only "Aperture". They are taken as the diameter of the
  entrance pupil, as in the infrared half.
- The focal length was calculated for a far object: 15.62, 27.11, 45.56, 51.22 mm. The paraxial
  image lies 21.23, 21.14, 20.94, 20.99 mm behind the mirror, the picture plane at 21 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
