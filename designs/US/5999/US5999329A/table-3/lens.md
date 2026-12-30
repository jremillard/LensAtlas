# Zoom lens, 6 elements, 7.2 to 20.5 mm, f/3.98 to 6.23

- lens: US5999329A/table-3
- source: US5999329A
- example: Third Embodiment (Table 3) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.5
- f_number: 3.98 to 6.23
- half_field_deg: 23.39 to 8.575
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 7.2 to 20.5 mm at f/3.98 to 6.23, with a
half field of 23.39 to 8.575 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.98 | 23.39 | 9.3325 | 0.3 | 3.3994 | 1 |
| 2 | 14 | 5.57 | 12.38 | 3.9603 | 0.6453 | 8.4263 | 1 |
| 3 | 20.5 | 6.23 | 8.575 | 1.35 | 1.2136 | 10.4683 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.7444 | 0.8 | 1.51872 / 64.2 | element 1 |
| 2 | 6.5605 | d2 | air |  |
| 3 | 10.2058 | 1.2 | 1.74794 / 44.87 | element 2 |
| 4 | -14.0342 | 0.1 | air |  |
| 5 | 3.7122 | 1.3 | 1.48914 / 70.45 | element 3 |
| 6 | 18.3887 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -12.4858 | 0.8 | 1.85504 / 23.83 | element 4 |
| 9 | 3.2281 | 1.4 | air |  |
| 10 | 82.582 | 1.2 | 1.48914 / 70.45 | element 5 |
| 11 | -6.1375 | d11 | air |  |
| 12 | -462.4788 | 1.8 | 1.73432 / 28.31 | element 6 |
| 13 | -8.8696 | 0.5 | air |  |
| 14 | infinity | 3.05 | 1.51872 / 64.2 | protection glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Third Embodiment (Table 3) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.012 | printed | Third Embodiment (Table 3) in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Third Embodiment (Table 3) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.012 | printed | Third Embodiment (Table 3) in text.md |
| f_3 | focal length | position 3 | 20.5 | mm | 0.082 | printed | Third Embodiment (Table 3) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.012 | printed | Third Embodiment (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The changing space behind the second lens group is D6 in the lens table and D7 in the table of
  spaces. It is the space in front of the stop.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00089 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
