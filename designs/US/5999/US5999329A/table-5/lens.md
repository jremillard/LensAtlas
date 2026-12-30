# Zoom lens, 6 elements, 5.65 to 16.05 mm, f/4.04 to 6.6

- lens: US5999329A/table-5
- source: US5999329A
- example: Sixth Embodiment (Table 5) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.65 to 16.05
- f_number: 4.04 to 6.6
- half_field_deg: 28.91 to 10.96
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 5.65 to 16.05 mm at f/4.04 to 6.6, with a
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.65 | 4.04 | 28.91 | 10.2765 | 1 | 2.3615 | 0.5 | 0.9998599 |
| 2 | 11 | 5.65 | 15.64 | 4.3006 | 1.2945 | 7.0096 | 1.2562 | 1.276938 |
| 3 | 16.05 | 6.6 | 10.96 | 1.35 | 1.9619 | 7.8695 | 2.2356 | 1.720812 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2774 | 0.8 | 1.8042 / 46.51 | element 1 |
| 2 | 5.2675 | d2 | air |  |
| 3 | 13.6074 | 1.1 | 1.8045 / 39.63 | element 2 |
| 4 | -15.1669 | 0.1 | air |  |
| 5 | 3.4066 | 1.3 | 1.5168 / 64.2 | element 3 |
| 6 | -149.6958 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -6.654 | 0.8 | 1.84666 / 23.83 | element 4 |
| 9 | 2.877 | 1.8 | air |  |
| 10 | -54.0995 | 1.498 | 1.51823 / 58.96 | element 5 |
| 11 | -4.046 | d11 | air |  |
| 12 | -158.8832 | 2.114 | 1.62041 / 60.35 | element 6 |
| 13 | -7.8881 | d13 | air |  |
| 14 | infinity | 3.05 | 1.5168 / 64.2 | protection glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.65 | mm | 0.0226 | printed | Sixth Embodiment (Table 5) in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | Sixth Embodiment (Table 5) in text.md |
| f_3 | focal length | position 3 | 16.05 | mm | 0.0642 | printed | Sixth Embodiment (Table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the glass behind surface 5 is printed as 1.200. It is taken as 1.300: only so do
  all three focal lengths follow (within 0.01 %, 2.4 % off as printed), and so do the printed focal
  length of the second group (3.8857) and the printed magnifications of the third group (3.6469 and
  5.5013).
- In the second and third position the picture lies 1.28 and 1.72 mm behind the last surface, not at
  the printed 1.000 mm. The space d13 is probably misprinted there (1.2562 and 2.2356); it changes
  neither the focal length nor the sharpness on the axis.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0029 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
