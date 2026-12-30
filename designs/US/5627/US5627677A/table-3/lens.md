# Camera lens with converter that steadies the picture, 11 elements, 82.56 mm, f/2.87

- lens: US5627677A/table-3
- source: US5627677A
- example: Table 3 in text.md
- type: camera lens with teleconverter
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 75.086 to 82.56
- f_number: 2.87
- half_field_deg: 14.66
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Nikon Corporation from the patent "Rear conversion lens with
vibration-reduction function". It has 11 elements with spherical surfaces only. The focal length is
75.086 to 82.56 mm at f/2.87, with a half field of 14.66 degrees. The table gives 2 positions.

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

| position | focal length | magnification | object distance | F-number | half field (deg) | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 82.56 | not given | infinity | 2.87 | 14.66 | 1 | 44.015 |
| 2 | 75.086 | -0.08282 | 982.32 | 2.87 | 14.66 | 5.682 | 39.333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41 | 4.6 | 1.79631 | element 1 |
| 2 | 197.9 | 0.1 | air |  |
| 3 | 21.4 | 4.7 | 1.78797 | element 2 |
| 4 | 32.6 | 1 | air |  |
| 5 | 51 | 1.1 | 1.74 | element 3 |
| 6 | 16.2 | 13.1 | air |  |
| 7 | -16.5 | 1.3 | 1.74 | element 4 |
| 8 | -100 | 5.4 | 1.74443 | element 5 |
| 9 | -20.64 | 0.1 | air |  |
| 10 | 204.3 | 3.45 | 1.79631 | element 6 |
| 11 | -49.652 | d11 | air |  |
| 12 | 133.224 | 2.5 | 1.59507 | element 7 |
| 13 | -51.185 | 0.5 | air |  |
| 14 | -190.941 | 1 | 1.84042 | element 8 |
| 15 | 24.05 | 0.5 | air |  |
| 16 | 27.742 | 4 | 1.59507 | element 9 |
| 17 | -109.987 | 1.5 | air |  |
| 18 | -31.5 | 1 | 1.84042 | element 10 |
| 19 | 2854.3 | 0.1 | air |  |
| 20 | 37.807 | 2.5 | 1.53172 | element 11 |
| 21 | 111.841 | d21 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.56 | mm | 0.33 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 44.015 | mm | 0.08 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.333 | mm | 0.08 | printed | Table 3 in text.md |
| f_converter | focal length of surfaces 12 to 21 |  | -75.263 | mm | 0.05 | printed | Table 3 in text.md |
| magnification_2 | magnification | position 2 | -0.08282 |  | 0.0002 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The camera lens in front is part of the table: 51.6 mm, surfaces 1 to 11. The converter, surfaces
  12 to 21, has the printed focal length -75.263 mm. The converter moves for focusing, and sideways
  against shaking hands.
- The patent prints no Abbe numbers.
- The object distance 1.0 m of the near setting is not printed. It is calculated from the printed
  magnification, and the image distance then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
