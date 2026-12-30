# Zoom lens, 15 elements, 11.25 to 65 mm, f/1.23 to 1.44

- lens: US4720181A/embodiment-7
- source: US4720181A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.25 to 65
- f_number: 1.23 to 1.44
- half_field_deg: 26.15 to 4.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 15 elements with spherical surfaces only. The focal length is 11.25 to 65 mm at
f/1.23 to 1.44, with a half field of 26.15 to 4.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 11.25 | 1.23 | 26.15 | 1.2 | 30.219 | 2.605 | 7.66064 |
| 2 | 25 | not given | not given | 16.875 | 11.949 | 5.2 | 7.649447 |
| 3 | 65 | 1.44 | 4.85 | 28.324 | 3.5 | 2.2 | 7.571162 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.613 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 46.557 | 9.3 | 1.6918 / 54.75 | element 2 |
| 3 | -160.769 | 0.1 | air |  |
| 4 | 40.6 | 5.4 | 1.691 / 54.75 | element 3 |
| 5 | 120.128 | d5 | air |  |
| 6 | 363.669 | 1 | 1.7725 / 49.77 | element 4 |
| 7 | 17.144 | 4.45 | air |  |
| 8 | -21.412 | 1 | 1.691 / 54.75 | element 5 |
| 9 | 18.524 | 4 | 1.80518 / 25.43 | element 6 |
| 10 | -686.341 | d10 | air |  |
| 11 | -26.942 | 1 | 1.77551 / 37.9 | element 7 |
| 12 | -208.243 | d12 | air |  |
| 13 | -477.327 | 4.2 | 1.691 / 54.75 | element 8 |
| 14 | -30.266 | 0.1 | air |  |
| 15 | 72.735 | 4.2 | 1.691 | element 9 |
| 16 | -72.735 | 2.5 | air |  |
| 17 | infinity | 7 | air | stop |
| 18 | 36.015 | 4.3 | 1.691 / 54.75 | element 10 |
| 19 | -2984.094 | 3.8 | air |  |
| 20 | -27.206 | 1.3 | 1.80518 / 25.43 | element 11 |
| 21 | -145.916 | 9.9 | air |  |
| 22 | 54.202 | 4.6 | 1.691 / 54.75 | element 12 |
| 23 | -43.54 | 0.1 | air |  |
| 24 | 24.771 | 1.2 | 1.80518 / 25.43 | element 13 |
| 25 | 14.522 | 3 | air |  |
| 26 | 27.815 | 3.7 | 1.691 / 54.75 | element 14 |
| 27 | -158.588 | 8 | air |  |
| 28 | infinity | 5 | 1.5168 / 64.12 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.25 | mm | 0.045 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- f_3 is printed as 65.0 and calculated as 65.27 mm, and the image moves by 0.1 mm between the
  positions; one number may be slightly misprinted.
- The image distance is not printed. The printed total length, 132.8 mm, gives 7.63 mm behind the
  last surface; calculated: 7.66 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -227 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
