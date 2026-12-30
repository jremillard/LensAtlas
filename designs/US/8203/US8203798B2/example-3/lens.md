# Endoscope objective with focusing, 9 elements, 1.3 mm, f/7.65

- lens: US8203798B2/example-3
- source: US8203798B2
- example: Example 3, tables 5 and 6, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.3 to 1.28
- f_number: 7.65 to 7.79
- half_field_deg: 72.9 to 69.3
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope by Olympus from the patent "Objective optical system". It
has 9 elements. One or two groups move to focus from 15 mm down to 5 mm in front of the lens, with a
view of about 145.8 degrees across.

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

| position | focal length | object distance | F-number | half field (deg) | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1.3 | 15 | 7.65 | 72.9 | 0.86 | 0.34 |
| 2 | 1.28 | 5 | 7.79 | 69.3 | 0.76 | 0.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.88814 / 40.78 | element 1 |
| 2 | 0.995 | 0.51 | air |  |
| 3 | infinity | 0.3 | 1.51825 / 64.14 | filter |
| 4 | infinity | 0.96 | air |  |
| 5 | 9.465 | 0.52 | 1.77621 / 49.60 | element 3 |
| 6 | -0.9 | 0.66 | 1.85504 / 23.78 | element 4 |
| 7 | -1.411 | 0.08 | air |  |
| 8 | -1.362 | 0.32 | 1.74435 / 52.64 | element 5 |
| 9 | -2.248 | 0.02 | air |  |
| 10 | 0.917 | 0.28 | 1.85504 / 23.78 | element 6 |
| 11 | 0.715 | 0.35 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 4.535 | 0.77 | 1.48915 / 70.23 | element 7 |
| 14 | -1.59 | d14 | air |  |
| 15 | -22.772 | 0.32 | 1.93429 / 18.90 | element 8 |
| 16 | 2.302 | 1.45 | 1.48915 / 70.23 | element 9 |
| 17 | -2.273 | 0.19 | air |  |
| 18 | -1.834 | 0.24 | 1.70442 / 30.13 | element 10 |
| 19 | -2.414 | 0.15 | air |  |
| 20 | infinity | 0.3 | 1.52498 / 59.89 | filter |
| 21 | infinity | 0.13 | air |  |
| 22 | infinity | 0.75 | 1.51825 / 64.14 | cover glass |
| 23 | infinity | 0.5 | 1.50801 / 60.00 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.3 | mm | 0.0052 | printed | lens table of Example 3, tables 5 and 6 in text.md |
| f_2 | focal length | position 2 | 1.28 | mm | 0.00512 | printed | lens table of Example 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance is counted from surface 1.
- The space 21 is printed as 0.51. With it the image falls 0.55 mm in front of the image plane at
  both settings, although the printed focal lengths of the lens and of its three groups follow. The
  spaces behind the last lens (17 to 23 in the table) are the same as in example 2, so one of them
  is wrong. The air space 0.13 used here is calculated. With it the lens is sharp to 2 um over the
  inner 70 percent of the field, as the others are.
- The table was read by an AI from the text of the patent and traced before it was taken.
