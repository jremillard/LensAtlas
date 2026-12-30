# Camera lens, 7 elements, 146.97 mm, f/2.9, at three distances

- lens: US6313955B1/embodiment-2
- source: US6313955B1
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 133.12 to 146.97
- f_number: 2.9
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-focusing telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 146.97 mm at f/2.9,
with a half field of 13.2 degrees. It is focused by moving the rear lenses; the table gives the
spaces for a distant object and two near ones.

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

| position | focal length | magnification | object distance | F-number | half field (deg) | d7 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 146.97 | not given | infinity | 2.9 | 13.2 | 30.18 | 76.37 |
| 2 | 144.06 | -0.025 | 5866.54 | 2.9 | not given | 24.56 | 81.99 |
| 3 | 133.12 | -0.145 | 1037.91 | 2.9 | not given | 1.22 | 105.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.096 | 9.81 | 1.72916 / 54.7 | element 1 |
| 2 | 344.587 | 0.31 | air |  |
| 3 | 47 | 5.51 | 1.618 / 63.4 | element 2 |
| 4 | 73.35 | 4.9 | air |  |
| 5 | 228.536 | 3 | 1.64769 / 33.8 | element 3 |
| 6 | 32.889 | 9.94 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 100.59 | 3.92 | 1.804 / 46.6 | element 4 |
| 9 | -1020.662 | 1.56 | air |  |
| 10 | -75.545 | 2.5 | 1.6727 / 32.1 | element 5 |
| 11 | 140.152 | 1.45 | air |  |
| 12 | -263.618 | 2.5 | 1.64769 / 33.8 | element 6 |
| 13 | 382.905 | 5.94 | air |  |
| 14 | 380.579 | 6.31 | 1.834 / 37.2 | element 7 |
| 15 | -72.136 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 146.97 | mm | 0.588 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 76.37 | mm | 0.88182 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 81.99 | mm | 0.8643734938 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial image distance from the last surface | position 3 | 105.33 | mm | 0.798748875 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the focal length is printed as 147.97; the table gives 146.97. The printed
  back focus and the printed magnifications -0.025 and -0.145 at the near positions all follow with
  146.97.
- The table was read by an AI from the text of the patent and traced before it was taken.
