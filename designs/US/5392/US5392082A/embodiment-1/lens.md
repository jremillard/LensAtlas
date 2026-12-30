# Camera lens, 3 elements, 35.88 to 36 mm, f/3.7

- lens: US5392082A/embodiment-1
- source: US5392082A
- example: Numerical Value Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.88 to 36
- f_number: 3.7
- half_field_deg: 31 to 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A photo lens by Canon for a compact camera that also makes cropped "telephoto" pictures. For these
it widens one air space, and the middle of the picture gets sharper. It has 3 elements. The focal
length is 35.88 to 36 mm at f/3.7, with a half field of 31 to 16.7 degrees.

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
| 1 | 36 | 3.7 | 31 | 2.02 | 27.28 |
| 2 | 35.88 | 3.7 | 16.7 | 2.52 | 27.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.29 | 3.6 | 1.7865 / 50 | element 1 |
| 2 | 33.9 | 0.8 | air |  |
| 3 | -69.01 | 0.8 | 1.68893 / 31.1 | element 2 |
| 4 | 9.54 | d4 | air |  |
| 5 | 56.47 | 1.21 | 1.8061 / 40.9 | element 3 |
| 6 | -26.85 | 1.21 | air |  |
| 7 | infinity | d7 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Numerical Value Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 27.28 | mm | 0.25 | printed | Numerical Value Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35.88 | mm | 0.144 | printed | Numerical Value Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.25 | mm | 0.25 | printed | Numerical Value Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is for "trimming photographing": the camera uses only the middle of the picture (half
  the field) and widens the space d4, which makes the middle sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
