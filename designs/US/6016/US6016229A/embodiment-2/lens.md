# Wide angle lens, 7 elements, 4.21 mm, f/3.51

- lens: US6016229A/embodiment-2
- source: US6016229A
- example: TABLE 2 in text.md
- type: wide angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 3.51
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide angle lens by Nikon Corporation from the patent "Wide-angle lens". It has 7 elements with
spherical surfaces only. The focal length is 4.21 mm at f/3.51, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3245 | 2.5186 | 1.54814 / 45.87 | element 1 |
| 2 | 38.3897 | 0.1 | air |  |
| 3 | 7.1482 | 1 | 1.77279 / 49.45 | element 2 |
| 4 | 2.6536 | 1.393 | air |  |
| 5 | 11.0226 | 1.2 | 1.77279 / 49.45 | element 3 |
| 6 | 3.4012 | 0.6508 | air |  |
| 7 | 129.2026 | 4.973 | 1.5168 / 64.1 | element 4 |
| 8 | -3.86354 | 1.5632 | air |  |
| 9 | infinity | 4.0605 | air | stop |
| 10 | 167.1742 | 1.0756 | 1.80458 / 25.5 | element 5 |
| 11 | 6.5225 | 3.0151 | 1.5168 / 64.1 | element 6 |
| 12 | -7.7212 | 0.1 | air |  |
| 13 | 14.296 | 2.6401 | 1.5168 / 64.1 | element 7 |
| 14 | -12.3161 | 8.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE 2 in text.md |
| bf | paraxial focus from the last surface |  | 8.2 | mm | 0.02526 | printed | TABLE 2 in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 6 |  | -3.538 | mm | 0.0283 | printed | parameters of embodiment 2 in text.md |
| fg2 | focal length of lens group 2, surfaces 7 to 8 |  | 7.352 | mm | 0.0588 | printed | parameters of embodiment 2 in text.md |
| fg3 | focal length of lens group 3, surfaces 10 to 14 |  | 8.988 | mm | 0.0719 | printed | parameters of embodiment 2 in text.md |
| fg23 | focal length of lens groups 2 and 3 together, surfaces 7 to 14 |  | 9.623 | mm | 0.077 | printed | parameters of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives an angle of view of about 75 degrees for the invention, not for this
  embodiment alone.
- The patent also prints the index at the g line (435.84 nm); it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
