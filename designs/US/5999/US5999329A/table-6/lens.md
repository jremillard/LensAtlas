# Zoom lens, 6 elements, 6.15 to 17.5 mm, f/4.04 to 6.6

- lens: US5999329A/table-6
- source: US5999329A
- example: Seventh Embodiment (Table 6) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 4.04 to 6.6
- half_field_deg: 28.91 to 10.96
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/4.04 to 6.6, with a
half field of 28.91 to 10.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 4.04 | 28.91 | 9.933 | 1 | 3.404 | 0.5131 | 1 |
| 2 | 12 | 5.65 | 15.64 | 4.4441 | 1.3281 | 8.5778 | 0.5 | 1 |
| 3 | 17.5 | 6.6 | 10.96 | 1.35 | 2.039 | 9.5658 | 1.8955 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.9886 | 0.8 | 1.713 / 53.93 | element 1 |
| 2 | 5.7141 | d2 | air |  |
| 3 | 14.8119 | 1.2 | 1.6228 / 56.93 | element 2 |
| 4 | -8.1694 | 0.1 | air |  |
| 5 | 3.2454 | 1.2 | 1.51823 / 58.96 | element 3 |
| 6 | 12.6058 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8.4919 | 0.8 | 1.79504 / 28.56 | element 4 |
| 9 | 2.9679 | 1.6 | air |  |
| 10 | -173.2507 | 1.4 | 1.48749 / 70.45 | element 5 |
| 11 | -4.3661 | d11 | air |  |
| 12 | -211.732 | 1.7 | 1.62041 / 60.35 | element 6 |
| 13 | -7.8881 | d13 | air |  |
| 14 | infinity | 3.05 | 1.5168 / 64.2 | protection glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | Seventh Embodiment (Table 6) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.012 | printed | Seventh Embodiment (Table 6) in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Seventh Embodiment (Table 6) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.012 | printed | Seventh Embodiment (Table 6) in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | Seventh Embodiment (Table 6) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.012 | printed | Seventh Embodiment (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of the table prints the focal lengths 5.65, 11.00 and 16.05 of the embodiment before.
  The table of spaces prints 6.15, 12.00 and 17.50, and these follow. F-numbers and field angles
  come from the same heading, so they may belong to the embodiment before too.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0023 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
