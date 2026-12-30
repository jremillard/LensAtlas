# Zoom lens, 8 elements, 28.09 to 48.06 mm

- lens: US4413887A/embodiment-3
- source: US4413887A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.09 to 48.06
- half_field_deg: 37.6 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Olympus for 35 mm film with a negative front group and a positive rear
group, 28 to 48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d8 | d16 |
|---|---|---|---|---|
| 1 | 28.09 | 37.6 | 24.21 | 38.58922 |
| 2 | 48.06 | 24.2 | 0.91 | 52.42765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.042 | 3.1 | 1.51825 / 64.15 | element 1 |
| 2 | 1906.586 | 0.1 | air |  |
| 3 | 108.871 | 1.46 | 1.73234 / 54.68 | element 2 |
| 4 | 19.33 | 8.52 | air |  |
| 5 | -78.996 | 1.2 | 1.73234 / 54.68 | element 3 |
| 6 | 52.609 | 2.17 | air |  |
| 7 | 40.258 | 4.2 | 1.81077 / 40.95 | element 4 |
| 8 | -212.269 | d8 | air |  |
| 9 | 45.876 | 7.79 | 1.61377 / 55.92 | element 5 |
| 10 | -67.744 | 0.41 | air |  |
| 11 | 22.403 | 2.59 | 1.6177 / 51.17 | element 6 |
| 12 | 118.006 | 3.23 | air |  |
| 13 | -59.26 | 8.49 | 1.79177 / 26.22 | element 7 |
| 14 | 21.536 | 2.16 | air |  |
| 15 | 250.069 | 3.23 | 1.72372 / 46.03 | element 8 |
| 16 | -26.092 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 1.75 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 48.06 | mm | 1.75 | printed | Embodiment 3 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -46.874 | mm | 0.1 | printed | Embodiment 3 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 35.192 | mm | 0.1 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed longest focal length is 48.06. The table gives 46.49. The two groups have the printed
  focal lengths, so the lens data are right.
- US4368953A prints the same lens with another smallest space d_8.
- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
