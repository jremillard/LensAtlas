# Endoscope objective with focusing, 8 elements, 1.29 mm, f/6.5

- lens: US8203798B2/example-2
- source: US8203798B2
- example: Example 2, tables 3 and 4, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.29 to 1.3
- f_number: 6.5 to 6.68
- half_field_deg: 68.1 to 65.8
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 8 elements. One or two groups move to focus from 12.5 mm down to 4.5 mm in front of the lens,
with a view of about 136.2 degrees across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1.29 | 12.5 | 6.5 | 68.1 | 0.7 | 0.35 |
| 2 | 1.3 | 4.5 | 6.68 | 65.8 | 0.31 | 0.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.88814 / 40.78 | element 1 |
| 2 | 1.035 | 1.09 | air |  |
| 3 | -2.902 | 1.37 | 1.77621 / 49.60 | element 2 |
| 4 | -2.667 | 0.03 | air |  |
| 5 | 3.461 | 0.9 | 1.74435 / 52.64 | element 3 |
| 6 | -4.01 | 0.09 | air |  |
| 7 | 1.69 | 0.31 | 1.85504 / 23.78 | element 4 |
| 8 | 1.137 | 0.08 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -3.617 | 1.32 | 1.48915 / 70.23 | element 5 |
| 11 | -1.815 | d11 | air |  |
| 12 | 4.73 | 0.32 | 1.93429 / 18.90 | element 6 |
| 13 | 2.4 | 1.63 | 1.48915 / 70.23 | element 7 |
| 14 | -1.919 | 0.34 | 1.70442 / 30.13 | element 8 |
| 15 | -2.988 | 0.15 | air |  |
| 16 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 17 | infinity | 0.51 | air |  |
| 18 | infinity | 0.75 | 1.51825 / 64.14 | cover glass |
| 19 | infinity | 0.5 | 1.50801 / 60.00 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.29 | mm | 0.00516 | printed | lens table of Example 2, tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 1.3 | mm | 0.0052 | printed | lens table of Example 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The thickness of surface 10 is printed as 0.32. With 1.32 the printed focal lengths 1.29 and 1.30,
  the ratio of the focal lengths of groups 2 and 3 (0.84) and that of groups 1 and 2 (0.66 without
  its sign) follow, and the blur over the whole field falls from up to 12 um to below 2 um. With
  0.32 the focal lengths are 2 percent too long. So 1.32 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
