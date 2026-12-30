# Zoom projection lens for liquid crystal projectors, 49.77 mm setting, f/3.3

- lens: US6417972B1/embodiment-1
- source: US6417972B1
- example: First embodiment, Table 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.77
- f_number: 3.3
- half_field_deg: 24.78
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
- Stop: surface 11.
- F-number 3.3 (at the short end).
- Half field: 24.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.12 | 5.11 | 1.806/40.7 |  |
| 2 | -1022.77 | 2.31 | air |  |
| 3 | 126.24 | 2.4 | 1.806/40.7 |  |
| 4 | 31.25 | 9.83 | air |  |
| 5 | 29.88 | 4.31 | 1.80554/32 |  |
| 6 | 34.58 | 17.92 | air |  |
| 7 | -66.96 | 2 | 1.5953/35.3 |  |
| 8 | 38.61 | 0.75 | air |  |
| 9 | 44.24 | 6.09 | 1.8055/31.58 |  |
| 10 | -282.39 | 38.09 | air |  |
| 11 | 63.16 | 4.18 | 1.66524/43.18 |  |
| 12 | -165.95 | 34.27 | air |  |
| 13 | -34.49 | 6.68 | 1.76107/29.33 |  |
| 14 | 146.96 | 7.73 | 1.63022/57.73 |  |
| 15 | -56.93 | 8.95 | air |  |
| 16 | 678.37 | 2.2 | 1.80529/30.28 |  |
| 17 | 93.77 | 4.01 | air |  |
| 18 | -2417.1 | 6.61 | 1.54296/64.03 |  |
| 19 | -69.84 | 0.2 | air |  |
| 20 | 88.59 | 9.51 | 1.72492/51.52 |  |
| 21 | -142.63 | 1.5 | air |  |
| 22 | infinity | 45 | 1.5168/64.17 | prism |
| 23 | infinity | 10 | air |  |
| 24 | infinity | 35 | 1.71736/29.51 | prism |
| 25 | infinity | 8 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.77 | mm | 0.15 | printed | First embodiment, Table 1, in text.md |
| f1 | focal length of the first group |  | -117.48 | mm | 0.7 | printed | text.md: f1 |
| f2 | focal length of the second group |  | -364.75 | mm | 1.5 | printed | text.md: f2 |
| f3 | focal length of the third group |  | 83.67 | mm | 0.35 | printed | text.md: f3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for the short end of the zoom and a screen at 4.3 m, as the drawings of the
  aberrations say.
- The spaces for the long end (69.68 mm) are not printed.
- The drum stands 0.1 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- The table was read by an AI from the text of the patent and traced before it was taken.
