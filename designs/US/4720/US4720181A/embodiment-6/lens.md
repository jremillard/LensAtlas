# Zoom lens, 16 elements, 6.13 to 35.2 mm, f/1.03 to 1.11

- lens: US4720181A/embodiment-6
- source: US4720181A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.13 to 35.2
- f_number: 1.03 to 1.11
- half_field_deg: 24.65 to 4.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 16 elements with spherical surfaces only. The focal length is 6.13 to 35.2 mm at
f/1.03 to 1.11, with a half field of 24.65 to 4.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 6.13 | 1.03 | 24.65 | 1 | 17.578 | 2.309 | 4.235403 |
| 2 | 14 | not given | not given | 10.29 | 6.78 | 3.817 | 4.237469 |
| 3 | 35.2 | 1.11 | 4.55 | 16.488 | 2.6 | 1.8 | 4.242919 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.009 | 1.4 | 1.80518 / 25.43 | element 1 |
| 2 | 26.69 | 7.45 | 1.5168 / 64.12 | element 2 |
| 3 | -138.664 | 0.1 | air |  |
| 4 | 25.402 | 5.55 | 1.691 / 54.75 | element 3 |
| 5 | 153.172 | d5 | air |  |
| 6 | 180.131 | 0.8 | 1.78881 / 47.32 | element 4 |
| 7 | 10.22 | 3.05 | air |  |
| 8 | -13.265 | 0.8 | 1.717 / 47.86 | element 5 |
| 9 | 11.452 | 3.4 | 1.80518 / 25.43 | element 6 |
| 10 | -218.82 | d10 | air |  |
| 11 | -17.204 | 0.8 | 1.781 / 44.55 | element 7 |
| 12 | -147.677 | d12 | air |  |
| 13 | -42.238 | 2.6 | 1.713 / 53.93 | element 8 |
| 14 | -18.197 | 0.1 | air |  |
| 15 | 41.755 | 3.4 | 1.713 / 53.93 | element 9 |
| 16 | -41.755 | 0.5 | air |  |
| 17 | infinity | 6 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 2 | air |  |
| 19 | infinity | 3 | air | stop |
| 20 | 23.969 | 3.7 | 1.691 / 54.75 | element 11 |
| 21 | -90.513 | 2.2 | air |  |
| 22 | -17.118 | 0.9 | 1.80518 / 25.43 | element 12 |
| 23 | -188.249 | 5.2 | air |  |
| 24 | 32.366 | 3.9 | 1.691 / 54.75 | element 13 |
| 25 | -27.716 | 0.1 | air |  |
| 26 | 17.075 | 0.9 | 1.80518 / 25.43 | element 14 |
| 27 | 9.155 | 1.9 | air |  |
| 28 | 12.745 | 3.3 | 1.691 / 54.75 | element 15 |
| 29 | -91.585 | 4 | air |  |
| 30 | infinity | 2.8 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.13 | mm | 0.0245 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 35.2 | mm | 0.141 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 16 is printed as -14.755 and that of surface 23 as 188.249. Read as -41.755
  (the lens is symmetric, as in the other embodiments) and -188.249, the focal lengths and the total
  length follow to 0.1 percent; as printed the focal length is 7.87 mm and the image is inside the
  lens.
- The image distance is not printed. The printed total length, 95.0 mm, gives 4.26 mm behind the
  last surface; calculated: 4.24 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -774 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
