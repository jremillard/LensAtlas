# Zoom lens, 16 elements, 7.22 to 43.86 mm, f/1.2

- lens: US4062621A/table-1
- source: US4062621A
- example: Table 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.22 to 43.86
- f_number: 1.2
- half_field_deg: 27.36 to 4.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Bell &amp; Howell Company from the patent "Large aperture extended range zoom lens".
It has 16 elements with spherical surfaces only. The focal length is 7.22 to 43.86 mm at f/1.2, with
a half field of 27.36 to 4.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.668 behind surface 19, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d5 | d10 | d15 | d28 |
|---|---|---|---|---|---|---|
| 1 | 7.22 | 27.36 | 1.491 | 38.321 | 1.7348 | 11.277 |
| 2 | 19.25 | 10.02 | 17.7851 | 17.1018 | 6.6573 | 11.277 |
| 3 | 43.86 | 4.46 | 27.1882 | 2.7508 | 11.6103 | 11.277 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.0901 | 1.702 | 1.755 / 27.6 | element 1 |
| 2 | 45.72 | 11.43 | 1.623 / 56.9 | element 2 |
| 3 | -233.4001 | 0.1016 | air |  |
| 4 | 50.3428 | 7.112 | 1.651 / 56.2 | element 3 |
| 5 | 301.7523 | d5 | air |  |
| 6 | 70.358 | 0.8 | 1.639 / 55.4 | element 4 |
| 7 | 16.8656 | 6.584 | air |  |
| 8 | -24.003 | 0.8 | 1.62 / 60.3 | element 5 |
| 9 | 19.1008 | 3.556 | 1.785 / 25.7 | element 6 |
| 10 | 59.9948 | d10 | air |  |
| 11 | 53.975 | 0.8 | 1.805 / 25.4 | element 7 |
| 12 | 21.3106 | 5.121 | 1.64 / 60.2 | element 8 |
| 13 | -31.623 | 0.1016 | air |  |
| 14 | 23.2664 | 3.15 | 1.691 / 54.8 | element 9 |
| 15 | 101.5237 | d15 | air |  |
| 16 | -45.5168 | 0.711 | 1.691 / 54.8 | element 10 |
| 17 | 12.8016 | 2.2758 | air |  |
| 18 | 14.6431 | 2.091 | 1.805 / 25.4 | element 11 |
| 19 | 27.432 | 14.224 | air |  |
| 20 | 17.272 | 3.226 | 1.744 / 44.8 | element 12 |
| 21 | -30.4292 | 1.6764 | air |  |
| 22 | -19.304 | 0.711 | 1.805 / 25.4 | element 13 |
| 23 | 17.1196 | 0.889 | air |  |
| 24 | 173.1519 | 4.496 | 1.805 / 25.4 | element 14 |
| 25 | 16.51 | 2.794 | 1.744 / 44.8 | element 15 |
| 26 | -21.8034 | 0.127 | air |  |
| 27 | 14.9758 | 3.023 | 1.734 / 51.5 | element 16 |
| 28 | 424.1817 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.22 | mm | 0.0289 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.277 | mm | 0.07 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 19.25 | mm | 0.077 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 11.277 | mm | 0.07 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 43.86 | mm | 0.175 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 11.277 | mm | 0.07 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the text says an aperture of at least f/1.2 over the whole range.
- In the patent a radius is positive if the surface is convex, on both sides of a lens. The signs
  are changed here to the usual ones. Radii R1, R3, R5 and so on are only in claim 1; the
  description leaves them out.
- The index of element 12 is printed as 1.774. Used: 1.744. That is the glass 1.744 / 44.8 of
  element 15 and of element 12 in table 2; with it all three focal lengths and the image distance
  agree. With 1.774 the focal lengths are 2.2 % too short.
- The thickness of element 13 is 0.711 in the description and 1.711 in the claim. 0.711 fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
