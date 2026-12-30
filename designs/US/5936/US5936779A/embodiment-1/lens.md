# Camera lens, 11 elements, 45.003 mm, f/2.81

- lens: US5936779A/embodiment-1
- source: US5936779A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 45.003 to 46.1
- f_number: 2.81
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 11 elements with
spherical surfaces only. The focal length is 45.003 to 46.1 mm at f/2.81, with a half field of 14.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 45.003 | infinity | 2.81 | 14.1 | 15.285 | 2.006026 |
| 2 | 45.319 | 4493.694 | 2.81 | not given | 16.729 | 2.006177 |
| 3 | 46.1 | 1314.947 | 2.81 | not given | 20.204 | 2.005979 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.691 | 6.3 | 1.71615 / 53.84 | element 1 |
| 2 | -227.338 | 0.45 | air |  |
| 3 | 19.461 | 3.95 | 1.48915 / 70.2 | element 2 |
| 4 | 14.454 | 5.28 | air |  |
| 5 | -41.998 | 2.6 | 1.67158 / 33.04 | element 3 |
| 6 | 23.287 | 5.26 | air |  |
| 7 | -105.001 | 6.83 | 1.48915 / 70.2 | element 4 |
| 8 | 30.998 | 3.8 | 1.85504 / 23.78 | element 5 |
| 9 | -278.888 | 3.54 | air |  |
| 10 | infinity | 5.05 | air | stop |
| 11 | -170.607 | 5.75 | 1.48915 / 70.2 | element 6 |
| 12 | -20.391 | 2.45 | 1.63004 / 35.7 | element 7 |
| 13 | -32.789 | 8.416 | air |  |
| 14 | -48.133 | 2.7 | 1.80642 / 34.97 | element 8 |
| 15 | 45.114 | 6.69 | 1.48915 / 70.2 | element 9 |
| 16 | -39.276 | 7.688 | air |  |
| 17 | 124.02 | 7.67 | 1.49845 / 81.61 | element 10 |
| 18 | -41.313 | d18 | air |  |
| 19 | 59.593 | 6.42 | 1.48915 / 70.2 | element 11 |
| 20 | -1030.16 | 2 | air |  |
| 21 | infinity | 18.5 | 1.51825 / 64.15 | glass block |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 50.5 | 1.69979 / 55.52 | glass block |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.003 | mm | 0.18 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass block is the prism or filter in front of the picture; everything is listed as plane
  plates.
- Surface 9: the patent prints 278.8880. With the minus sign the focal length is 45.003 as printed,
  and the image stays in place to 0.001 for all three object distances.
- The space 18 changes for focusing; the object distances are printed and counted from surface 1.
  The image then stays in the same place.
- The table was read by an AI from the text of the patent and traced before it was taken.
