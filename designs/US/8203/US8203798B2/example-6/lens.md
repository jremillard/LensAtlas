# Endoscope objective with focusing, 5 elements, 1.68 mm, f/7.78

- lens: US8203798B2/example-6
- source: US8203798B2
- example: Example 6, tables 11 and 12, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.68 to 1.64
- f_number: 7.78 to 7.81
- half_field_deg: 80.4 to 77
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 5 elements. One or two groups move to focus from 11 mm down to 4.8 mm in front of the lens, with
a view of about 160.8 degrees across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 1.68 | 11 | 7.78 | 80.4 | 0.28 | 0.91 |
| 2 | 1.64 | 4.8 | 7.81 | 77 | 0.67 | 0.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.836 | 0.45 | 1.88814 / 40.78 | element 1 |
| 2 | 1.061 | 0.71 | air |  |
| 3 | infinity | 0.3 | 1.51564 / 75.00 | filter |
| 4 | infinity | d4 | air |  |
| 5 | 1.423 | 0.46 | 1.59911 / 39.24 | element 3 |
| 6 | 1.676 | d6 | air |  |
| 7 | infinity | 0.24 | air | stop |
| 8 | 7.8 | 0.94 | 1.77621 / 49.60 | element 4 |
| 9 | -3.339 | 1.18 | air |  |
| 10 | 3.041 | 1.51 | 1.48915 / 70.23 | element 5 |
| 11 | -2.041 | 0.39 | 1.93430 / 18.90 | element 6 |
| 12 | -5.339 | 0.58 | air |  |
| 13 | infinity | 0.4 | 1.52498 / 59.89 | filter |
| 14 | infinity | 1.42 | air |  |
| 15 | infinity | 0.8 | 1.51825 / 64.14 | cover glass |
| 16 | infinity | 0.65 | 1.50801 / 60.00 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.68 | mm | 0.00672 | printed | lens table of Example 6, tables 11 and 12 in text.md |
| f_2 | focal length | position 2 | 1.64 | mm | 0.00656 | printed | lens table of Example 6, tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
