# Endoscope objective with focusing, 8 elements, 1.28 mm, f/6.09

- lens: US8203798B2/example-1
- source: US8203798B2
- example: Example 1, tables 1 and 2, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.28 to 1.31
- f_number: 6.09 to 6.28
- half_field_deg: 67.8 to 64.7
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 8 elements. One or two groups move to focus from 12 mm down to 4.5 mm in front of the lens, with
a view of about 135.6 degrees across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 1.28 | 12 | 6.09 | 67.8 | 1.42 | 0.23 |
| 2 | 1.31 | 4.5 | 6.28 | 64.7 | 1.17 | 0.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.88814 / 40.78 | element 1 |
| 2 | 1.115 | 1.59 | air |  |
| 3 | -26.666 | 1.21 | 1.77621 / 49.60 | element 2 |
| 4 | -2.065 | 0.02 | air |  |
| 5 | 1.662 | 0.28 | 1.77621 / 49.60 | element 3 |
| 6 | 1.83 | 0.36 | 1.93429 / 18.90 | element 4 |
| 7 | 1.239 | 0.18 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 1.06 | 1.48915 / 70.23 | element 5 |
| 10 | -1.735 | d10 | air |  |
| 11 | -1.97 | 0.36 | 1.58482 / 40.75 | element 6 |
| 12 | -2.281 | 0.07 | air |  |
| 13 | 4.155 | 1.1 | 1.48915 / 70.23 | element 7 |
| 14 | -2.021 | 0.32 | 1.93429 / 18.90 | element 8 |
| 15 | -4.362 | 0.23 | air |  |
| 16 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 17 | infinity | 0.51 | air |  |
| 18 | infinity | 0.75 | 1.51825 / 64.14 | cover glass |
| 19 | infinity | 0.49 | 1.50801 / 60.00 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.28 | mm | 0.00512 | printed | lens table of Example 1, tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 1.31 | mm | 0.00524 | printed | lens table of Example 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
