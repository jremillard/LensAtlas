# Endoscope objective with focusing, 8 elements, 1.62 mm, f/6.56

- lens: US8203798B2/example-5
- source: US8203798B2
- example: Example 5, tables 9 and 10, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.62 to 1.52
- f_number: 6.56 to 6.62
- half_field_deg: 64.4 to 65.9
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 8 elements. One or two groups move to focus from 12 mm down to 5.4 mm in front of the lens, with
a view of about 128.8 degrees across.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1.62 | 12 | 6.56 | 64.4 | 0.18 | 0.32 |
| 2 | 1.52 | 5.4 | 6.62 | 65.9 | 0.35 | 0.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.42 | 1.88814 / 40.78 | element 1 |
| 2 | 1.475 | 0.65 | air |  |
| 3 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 4 | infinity | 0.05 | air |  |
| 5 | 3.85 | 0.64 | 1.73234 / 54.68 | element 3 |
| 6 | -3.7 | 0.25 | air |  |
| 7 | -3.067 | 0.34 | 1.77621 / 49.60 | element 4 |
| 8 | 4.121 | 0.33 | 1.85504 / 23.78 | element 5 |
| 9 | 5.78 | d9 | air |  |
| 10 | 1.998 | 0.55 | 1.77621 / 49.60 | element 6 |
| 11 | 7.369 | 0.77 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 5.267 | 1.03 | 1.77621 / 49.60 | element 7 |
| 14 | 95.318 | 0.69 | air |  |
| 15 | 2.536 | 1.41 | 1.73234 / 54.68 | element 8 |
| 16 | -2.309 | 0.28 | 1.85504 / 23.78 | element 9 |
| 17 | 190.963 | 0.3 | air |  |
| 18 | infinity | 0.4 | 1.51564 / 75.00 | filter |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.75 | 1.51825 / 64.14 | cover glass |
| 21 | infinity | 0.55 | 1.61379 / 50.20 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.62 | mm | 0.00648 | printed | lens table of Example 5, tables 9 and 10 in text.md |
| f_2 | focal length | position 2 | 1.52 | mm | 0.00608 | printed | lens table of Example 5, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
