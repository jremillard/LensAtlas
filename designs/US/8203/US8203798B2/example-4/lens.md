# Endoscope objective with focusing, 9 elements, 1.46 mm, f/7.76

- lens: US8203798B2/example-4
- source: US8203798B2
- example: Example 4, tables 7 and 8, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.46 to 1.37
- f_number: 7.76 to 7.74
- half_field_deg: 62.6 to 65.8
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 9 elements. One or two groups move to focus from 15 mm down to 5.2 mm in front of the lens, with
a view of about 125.2 degrees across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d11 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1.46 | 15 | 7.76 | 62.6 | 0.2 | 1.52 |
| 2 | 1.37 | 5.2 | 7.74 | 65.8 | 0.24 | 1.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.88814 / 40.78 | element 1 |
| 2 | 2 | 0.86 | air |  |
| 3 | 2.799 | 0.27 | 1.77621 / 49.60 | element 2 |
| 4 | 0.995 | 0.28 | air |  |
| 5 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 6 | infinity | 0.02 | air |  |
| 7 | 5.869 | 0.34 | 1.73234 / 54.68 | element 4 |
| 8 | -5.869 | 0.21 | 1.85504 / 23.78 | element 5 |
| 9 | -7.222 | 0.14 | air |  |
| 10 | 3.341 | 1.22 | 1.85504 / 23.78 | element 6 |
| 11 | 1.425 | d11 | air |  |
| 12 | 3.024 | 0.7 | 1.77621 / 49.60 | element 7 |
| 13 | -1.505 | 0.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 32.03 | 0.2 | 1.77621 / 49.60 | element 8 |
| 16 | 2.664 | 0.29 | air |  |
| 17 | 2.161 | 0.96 | 1.73234 / 54.68 | element 9 |
| 18 | -2.794 | 0.28 | 1.85504 / 23.78 | element 10 |
| 19 | 9.518 | 0.2 | air |  |
| 20 | infinity | 0.4 | 1.51564 / 75.00 | filter |
| 21 | infinity | 0.28 | air |  |
| 22 | infinity | 0.8 | 1.51825 / 64.14 | cover glass |
| 23 | infinity | 0.55 | 1.61379 / 50.20 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.46 | mm | 0.00584 | printed | lens table of Example 4, tables 7 and 8 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | lens table of Example 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
