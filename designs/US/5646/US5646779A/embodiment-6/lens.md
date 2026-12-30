# Camera lens, 12 elements, 283.42 to 293.99 mm, f/2.9

- lens: US5646779A/embodiment-6
- source: US5646779A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 283.42 to 293.99
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical system capable of correcting image
position". It has 12 elements with spherical surfaces only. The focal length is 283.42 to 293.99 mm
at f/2.9. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | d9 | d14 | d24 |
|---|---|---|---|---|---|---|
| 1 | 293.99 | infinity | 2.9 | 25.9474 | 22.08 | 83.631 |
| 2 | 283.42 | 2208.764 | not given | 42.4151 | 5.6123 | 83.631 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.0615 | 15 | 1.49782 / 82.52 | element 1 |
| 2 | -4171.0168 | 1.14 | air |  |
| 3 | 143.5217 | 14 | 1.435 / 94.98 | element 2 |
| 4 | -1026.4512 | 8.566 | air |  |
| 5 | -470.7706 | 5.899 | 1.7495 / 35.19 | element 3 |
| 6 | 385.2294 | 29.084 | air |  |
| 7 | 85.534 | 2.761 | 1.6516 / 58.5 | element 4 |
| 8 | 40.4354 | 15 | 1.49782 / 82.52 | element 5 |
| 9 | 139.9153 | d9 | air |  |
| 10 | -551.4153 | 7 | 1.72342 / 37.9 | element 6 |
| 11 | -62.9412 | 2.243 | 1.5186 / 69.98 | element 7 |
| 12 | 111.4623 | 5 | air |  |
| 13 | -110.3623 | 2.243 | 1.53996 / 59.6 | element 8 |
| 14 | 71.9391 | d14 | air |  |
| 15 | infinity | 3 | air | stop |
| 16 | 407.5412 | 6.2 | 1.49782 / 82.52 | element 9 |
| 17 | -89.3797 | 3.5 | air |  |
| 18 | -39.8769 | 5.8 | 1.80411 / 46.54 | element 10 |
| 19 | -56.4673 | 5.042 | air |  |
| 20 | -766.2726 | 6 | 1.49782 / 82.52 | element 11 |
| 21 | -58.0553 | 15.2 | air |  |
| 22 | infinity | 4.9 | air |  |
| 23 | infinity | 2 | 1.5168 / 64.1 | element 12 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 83.631 | mm | 0.1 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 83.631 | mm | 0.1 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near position is the closest distance, 2.5 m from object to image. The image then stays in
  place to 0.002 mm.
- The patent prints no focal length for this embodiment; it follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
