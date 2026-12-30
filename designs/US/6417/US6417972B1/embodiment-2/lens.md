# Zoom projection lens for liquid crystal projectors, 52.12 mm setting, f/3.34

- lens: US6417972B1/embodiment-2
- source: US6417972B1
- example: Second embodiment, Table 2, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 52.12
- f_number: 3.34
- half_field_deg: 23.75
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of eleven elements for a projector with liquid crystal panels, by the Industrial Technology
Research Institute in Taiwan. Its long distance to the panel leaves room for the prisms that join
the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4300 from surface 1.
- Stop: surface 10.
- F-number 3.34 (at the short end).
- Half field: 23.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.63 | 5.29 | 1.806/41 |  |
| 2 | -477.02 | 0.2 | air |  |
| 3 | 158.5 | 3 | 1.806/41 |  |
| 4 | 36.81 | 13.76 | air |  |
| 5 | 35.05 | 3.72 | 1.805/26 |  |
| 6 | 39.85 | 15.04 | air |  |
| 7 | -51.25 | 2 | 1.52614/50 |  |
| 8 | 1039.11 | 3.68 | 1.806/41 |  |
| 9 | -121.22 | 44.83 | air |  |
| 10 | 62.97 | 4.03 | 1.76443/41 |  |
| 11 | -258.44 | 32.68 | air |  |
| 12 | -38 | 9 | 1.79632/26 |  |
| 13 | 161.69 | 11 | 1.54751/64 |  |
| 14 | -69.17 | 8.53 | air |  |
| 15 | -3875.38 | 2.2 | 1.76397/27 |  |
| 16 | 106.44 | 3.39 | air |  |
| 17 | 3857.59 | 6.33 | 1.713/54 |  |
| 18 | -80.56 | 0.2 | air |  |
| 19 | 86.44 | 8.53 | 1.78848/42 |  |
| 20 | -238.24 | 2.34 | air |  |
| 21 | infinity | 45 | 1.5168/64 | prism |
| 22 | infinity | 10 | air |  |
| 23 | infinity | 35 | 1.71736/30 | prism |
| 24 | infinity | 8 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.12 | mm | 0.15 | printed | Second embodiment, Table 2, in text.md |
| f1 | focal length of the first group |  | -143.83 | mm | 0.7 | printed | text.md: f1 |
| f2 | focal length of the second group |  | -319.94 | mm | 1.5 | printed | text.md: f2 |
| f3 | focal length of the third group |  | 86.05 | mm | 0.35 | printed | text.md: f3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for the short end of the zoom and a screen at 4.3 m, as the drawings of the
  aberrations say.
- The spaces for the long end (72.97 mm) are not printed.
- Surfaces 8 and 9 of the table are cemented (distance 0) and are one surface here. So all later
  numbers are one lower than in the patent.
- The drum stands 0.0 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
