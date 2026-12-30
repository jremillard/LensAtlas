# Camera lens, 4 elements, 35.86 to 36.2 mm, f/2.9

- lens: US5392082A/embodiment-4
- source: US5392082A
- example: Numerical Value Embodiment 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.86 to 36.2
- f_number: 2.9
- half_field_deg: 31 to 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A photo lens by Canon for a compact camera that also makes cropped "telephoto" pictures. For these
it widens one air space, and the middle of the picture gets sharper. It has 4 elements. The focal
length is 35.86 to 36.2 mm at f/2.9, with a half field of 31 to 16.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36.2 | 2.9 | 31 | 1.47 | 26.06 |
| 2 | 35.86 | 2.9 | 16.7 | 2 | 26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.73 | 3.3 | 1.883 / 40.8 | element 1 |
| 2 | 39.32 | 1.2 | air |  |
| 3 | -101.44 | 2.2 | 1.80518 / 25.4 | element 2 |
| 4 | 11.54 | d4 | air |  |
| 5 | 31.68 | 3.93 | 1.834 / 37.2 | element 3 |
| 6 | -13.89 | 0.8 | 1.58144 / 40.8 | element 4 |
| 7 | -121.68 | 1 | air |  |
| 8 | infinity | d8 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Value Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 26.06 | mm | 0.25 | printed | Numerical Value Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 35.86 | mm | 0.143 | printed | Numerical Value Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26 | mm | 0.25 | printed | Numerical Value Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is for "trimming photographing": the camera uses only the middle of the picture (half
  the field) and widens the space d4, which makes the middle sharper.
- The patent prints b.f = 20.06 for the normal position. The table gives 26.05, and the trimming
  position has 26.00: read as 26.06, one digit different.
- The table was read by an AI from the text of the patent and traced before it was taken.
