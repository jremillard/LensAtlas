# Camera lens, 3 elements, 33.75 to 34 mm, f/3.5

- lens: US5392082A/embodiment-2
- source: US5392082A
- example: Numerical Value Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 33.75 to 34
- f_number: 3.5
- half_field_deg: 32.6 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A photo lens by Canon for a compact camera that also makes cropped "telephoto" pictures. For these
it widens one air space, and the middle of the picture gets sharper. It has 3 elements. The focal
length is 33.75 to 34 mm at f/3.5, with a half field of 32.6 to 17.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 |
|---|---|---|---|---|---|
| 1 | 34 | 3.5 | 32.6 | 1.95 | 25.81 |
| 2 | 33.75 | 3.5 | 17.7 | 2.45 | 25.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.78 | 3.59 | 1.7865 / 50 | element 1 |
| 2 | 33.6 | 0.87 | air |  |
| 3 | -55.86 | 1.01 | 1.68893 / 31.1 | element 2 |
| 4 | 10.32 | d4 | air |  |
| 5 | 47.12 | 1.79 | 1.8061 / 40.9 | element 3 |
| 6 | -25.77 | 1.21 | air |  |
| 7 | infinity | d7 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.136 | printed | Numerical Value Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.81 | mm | 0.25 | printed | Numerical Value Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 33.75 | mm | 0.135 | printed | Numerical Value Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.77 | mm | 0.25 | printed | Numerical Value Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is for "trimming photographing": the camera uses only the middle of the picture (half
  the field) and widens the space d4, which makes the middle sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
