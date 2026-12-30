# Endoscope objective with focusing, 5 elements, 1.32 mm, f/8.08

- lens: US8203798B2/example-8
- source: US8203798B2
- example: Example 8, tables 15 and 16, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.32 to 1.25
- f_number: 8.08 to 7.87
- half_field_deg: 80.8 to 74.6
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 5 elements. One or two groups move to focus from 13.5 mm down to 5 mm in front of the lens, with
a view of about 161.6 degrees across.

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
| 1 | 1.32 | 13.5 | 8.08 | 80.8 | 0.43 | 0.71 |
| 2 | 1.25 | 5 | 7.87 | 74.6 | 0.9 | 0.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.42 | 1.88814 / 40.78 | element 1 |
| 2 | 1.009 | 0.56 | air |  |
| 3 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 4 | infinity | d4 | air |  |
| 5 | 1.173 | 0.52 | 1.88814 / 40.78 | element 3 |
| 6 | 1.305 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 2.787 | 0.8 | 1.48915 / 70.23 | element 4 |
| 9 | -2.787 | 0.9 | air |  |
| 10 | 4.922 | 1.8 | 1.77621 / 49.60 | element 5 |
| 11 | -1.703 | 0.32 | 1.93430 / 18.90 | element 6 |
| 12 | -4.834 | 0.36 | air |  |
| 13 | infinity | 0.4 | 1.51564 / 75.00 | filter |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.9 | 1.51825 / 64.14 | cover glass |
| 16 | infinity | 0.7 | 1.61379 / 50.20 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.32 | mm | 0.00528 | printed | lens table of Example 8, tables 15 and 16 in text.md |
| f_2 | focal length | position 2 | 1.25 | mm | 0.005 | printed | lens table of Example 8, tables 15 and 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
