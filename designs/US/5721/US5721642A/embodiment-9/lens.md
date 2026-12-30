# Zoom lens, 9 elements, 31.822 to 68 mm, f/3.71 to 5.05

- lens: US5721642A/embodiment-9
- source: US5721642A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 31.822 to 68
- f_number: 3.71 to 5.05
- half_field_deg: 32.63 to 17.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 31.822 to 68 mm at f/3.71 to 5.05, with a half field of 32.63 to
17.57 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | infinity | 3.71 | 32.63 | 28.09724 | 9.80868 | 44.30215 |
| 2 | 50 | infinity | 4.29 | 23.575 | 12.76604 | 14.10148 | 55.34033 |
| 3 | 68 | infinity | 5.05 | 17.57 | 2.28664 | 10.32888 | 69.59184 |
| 4 | 31.822 | 376.7919 | not given | not given | 34.22707 | 3.67885 | 44.30218 |
| 5 | 43.489 | 376.7921 | not given | not given | 18.59607 | 8.27145 | 55.34035 |
| 6 | 56.792 | 376.7926 | not given | not given | 8.2486 | 4.36692 | 69.59183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9538 | 1.7 | 1.7481 / 52.3 | element 1 |
| 2 | 18.6729 | 9 | air |  |
| 3 | -1257.1068 | 1.2 | 1.7481 / 52.3 | element 2 |
| 4 | 67.2504 | 0.5 | air |  |
| 5 | 27.7414 | 3.6 | 1.79504 / 28.6 | element 3 |
| 6 | 51.393 | d6 | air |  |
| 7 | 34.7935 | 4 | 1.6516 / 58.5 | element 4 |
| 8 | -22.9172 | 1 | 1.60342 / 38 | element 5 |
| 9 | 313.8602 | 1 | air |  |
| 10 | 17.8387 | 1 | 1.75692 / 31.6 | element 6 |
| 11 | 15.378 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 18.7094 | 4 | 1.7495 / 35.2 | element 7 |
| 14 | 45.8231 | 1.5 | air |  |
| 15 | -368.2824 | 6 | 1.72825 / 28.3 | element 8 |
| 16 | 17.8973 | 2 | air |  |
| 17 | 39.4924 | 4.5 | 1.717 / 48 | element 9 |
| 18 | -68.5074 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
