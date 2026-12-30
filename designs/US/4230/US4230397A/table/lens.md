# Zoom lens, 16 elements, 7.61 to 56.98 mm, f/1.2

- lens: US4230397A/table
- source: US4230397A
- example: the lens table in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 7.61 to 56.98
- f_number: 1.2
- half_field_deg: 25.35 to 3.31
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Bell &amp; Howell Company from the patent "Large aperture extended range zoom lens".
It has 16 elements with spherical surfaces only. The focal length is 7.61 to 56.98 mm at f/1.2, with
a half field of 25.35 to 3.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d15 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.61 | 1524 | 1.2 | 25.35 | 4.2875 | 38.4048 | 1.6002 | 11.42482 |
| 2 | 25.67 | 1524 | 1.2 | 7.58 | 22.3952 | 14.257 | 7.6403 | 11.42731 |
| 3 | 56.98 | 1524 | 1.2 | 3.31 | 29.5554 | 2.5857 | 12.1514 | 11.40586 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.7589 | 1.651 | 1.755 / 27.6 | element 1 |
| 2 | 51.1988 | 12.7 | 1.62 / 60.4 | element 2 |
| 3 | -153.6954 | 0.1016 | air |  |
| 4 | 43.688 | 7.7978 | 1.651 / 55.9 | element 3 |
| 5 | 139.7 | d5 | air |  |
| 6 | 71.755 | 0.8128 | 1.639 / 55.4 | element 4 |
| 7 | 16.51 | 6.6294 | air |  |
| 8 | -24.003 | 0.8382 | 1.62 / 60.4 | element 5 |
| 9 | 19.1008 | 3.5052 | 1.785 / 25.8 | element 6 |
| 10 | 59.9948 | d10 | air |  |
| 11 | 58.928 | 0.889 | 1.805 / 25.4 | element 7 |
| 12 | 21.7424 | 5.6388 | 1.641 / 60.1 | element 8 |
| 13 | -30.226 | 0.1016 | air |  |
| 14 | 22.7203 | 3.1496 | 1.691 / 54.9 | element 9 |
| 15 | 93.1672 | d15 | air |  |
| 16 | -45.5168 | 0.7112 | 1.691 / 54.9 | element 10 |
| 17 | 12.8016 | 2.2352 | air |  |
| 18 | 14.6431 | 2.0574 | 1.805 / 25.4 | element 11 |
| 19 | 27.0256 | 11.049 | air |  |
| 20 | infinity | 3.556 | air | stop |
| 21 | 18.0848 | 3.6576 | 1.744 / 44.8 | element 12 |
| 22 | -32.8168 | 1.6002 | air |  |
| 23 | -21.9202 | 0.7112 | 1.805 / 25.4 | element 13 |
| 24 | 16.8656 | 0.7366 | air |  |
| 25 | 61.214 | 4.318 | 1.805 / 25.4 | element 14 |
| 26 | 14.5288 | 3.2512 | 1.744 / 44.8 | element 15 |
| 27 | -26.9494 | 0.127 | air |  |
| 28 | 14.732 | 2.5654 | 1.734 / 51.7 | element 16 |
| 29 | 463.9259 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.61 | mm | 0.0304 | printed | the lens table in text.md |
| f_2 | focal length | position 2 | 25.67 | mm | 0.103 | printed | the lens table in text.md |
| f_3 | focal length | position 3 | 56.98 | mm | 0.228 | printed | the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sign rule of this table is unusual: plus is a surface that curves outward from its lens, minus
  one that curves inward. Here the signs follow the usual rule, so those of every second surface are
  turned round. Two radii that touch without a space are one cemented surface.
- The object distance is not printed. With an object at infinity the focal lengths fit exactly, but
  the image moves by 1.7 mm. With an object at about 1.5 m (5 feet) it stays within 0.03 mm at all
  three positions, at 11.41 to 11.43 mm behind the lens (printed: 11.4529). So the variable spaces
  belong to such an object, and 1524 mm is used here.
- The text only names "the f/1.2 class" as unusually fast. F/1.2 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
