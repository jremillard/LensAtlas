# Camera lens with converter that steadies the picture, 15 elements, 382.2 mm, f/3.76

- lens: US5627677A/table-1
- source: US5627677A
- example: Table 1 in text.md
- type: camera lens with teleconverter
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 343.45 to 382.2
- f_number: 3.76
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Nikon Corporation from the patent "Rear conversion lens with
vibration-reduction function". It has 15 elements with spherical surfaces only. The focal length is
343.45 to 382.2 mm at f/3.76, with a half field of 3.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 382.2 | not given | infinity | 3.76 | 3.2 | 23.627 | 54.276 |
| 2 | 343.45 | -0.02245 | 16178.8 | 3.76 | 3.2 | 38.494 | 39.402 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 | plate |
| 2 | infinity | 0.6 | air |  |
| 3 | 117.215 | 14.4 | 1.49782 | element 1 |
| 4 | 9900.139 | 0.3 | air |  |
| 5 | 121.682 | 16.8 | 1.49782 / 16.8 | element 2 |
| 6 | -409.936 | 4.1 | air |  |
| 7 | -335.168 | 4.7 | 1.7495 | element 3 |
| 8 | 478.702 | 34.72 | air |  |
| 9 | 105.785 | 3.5 | 1.6968 | element 4 |
| 10 | 35.547 | 14.4 | 1.59319 | element 5 |
| 11 | 180.465 | 5.042 | air |  |
| 12 | -13034.117 | 6.6 | 1.80384 | element 6 |
| 13 | -80.574 | 2.3 | 1.58913 | element 7 |
| 14 | 119.999 | 5.1 | air |  |
| 15 | -174.189 | 2.3 | 1.67025 | element 8 |
| 16 | 65.069 | 15.956 | air |  |
| 17 | 147.298 | 7.6 | 1.49782 | element 9 |
| 18 | -71.751 | 2.5 | air |  |
| 19 | -54.416 | 2.3 | 1.80458 | element 10 |
| 20 | -175.616 | 9.4 | air |  |
| 21 | -269.771 | 5.4 | 1.74 | element 11 |
| 22 | -66.843 | 33.6 | air |  |
| 23 | infinity | 2 | 1.5168 | plate |
| 24 | infinity | d24 | air |  |
| 25 | 262.037 | 4 | 1.54814 | element 12 |
| 26 | -86.751 | 0.2 | air |  |
| 27 | -322.74 | 1.8 | 1.84042 | element 13 |
| 28 | 42.5 | 0.3 | air |  |
| 29 | 39.8 | 6.5 | 1.59507 | element 14 |
| 30 | -163.763 | 3 | air |  |
| 31 | -58.281 | 2 | 1.84042 | element 15 |
| 32 | -235.166 | d32 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 382.2 | mm | 1.53 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 54.276 | mm | 0.08 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.402 | mm | 0.08 | printed | Table 1 in text.md |
| f_converter | focal length of surfaces 25 to 32 |  | -171.253 | mm | 0.05 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.02245 |  | 0.0002 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The camera lens in front is part of the table: 294.0 mm, surfaces 1 to 24. The converter, surfaces
  25 to 32, has the printed focal length -171.253 mm. The converter moves for focusing, and sideways
  against shaking hands.
- The patent prints no Abbe numbers.
- The radius of surface 25 is printed as 262.837. Used here: 262.037. Then the focal lengths 382.20,
  213.819 and -171.253 mm and the image distance follow to 5 digits; as printed they are 0.05 to 0.1
  % off.
- The object distance 16.2 m of the near setting is not printed. It is calculated from the printed
  magnification, and the image distance then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
