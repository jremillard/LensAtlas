# Camera lens with converter that steadies the picture, 14 elements, 352.8 mm, f/3.47

- lens: US5627677A/table-2
- source: US5627677A
- example: Table 2 in text.md
- type: camera lens with teleconverter
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 352.8
- f_number: 3.47
- half_field_deg: 3.46
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Nikon Corporation from the patent "Rear conversion lens with
vibration-reduction function". It has 14 elements with spherical surfaces only. The focal length is
352.8 mm at f/3.47, with a half field of 3.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.46 degrees.
- Image plane at the printed distance, the last thickness.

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
| 24 | infinity | 23.588 | air |  |
| 25 | 11292.241 | 6.7 | 1.61293 | element 12 |
| 26 | -40 | 1.8 | 1.84042 | element 13 |
| 27 | -60.918 | 4 | air |  |
| 28 | -73.775 | 2 | 1.84042 | element 14 |
| 29 | 563.228 | 52.29 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 352.8 | mm | 1.41 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 52.29 | mm | 2.1168 | printed | Table 2 in text.md |
| f_converter | focal length of surfaces 25 to 29 |  | -232.835 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The camera lens in front is part of the table: 294.0 mm, surfaces 1 to 24. The converter, surfaces
  25 to 29, has the printed focal length -232.835 mm. The converter moves for focusing, and sideways
  against shaking hands.
- The patent prints no Abbe numbers.
- The near setting is left out: the printed magnification -0.00645 does not go with the printed
  distances (d24 35.992, image 39.886 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
