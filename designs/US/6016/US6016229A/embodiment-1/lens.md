# Wide angle lens, 7 elements, 4.202 mm, f/3.51

- lens: US6016229A/embodiment-1
- source: US6016229A
- example: TABLE 1 in text.md
- type: wide angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.202
- f_number: 3.51
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide angle lens by Nikon Corporation from the patent "Wide-angle lens". It has 7 elements with
spherical surfaces only. The focal length is 4.202 mm at f/3.51, with a half field of 37.5 degrees.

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
| 1 | 11.9 | 2.5 | 1.58144 / 40.89 | element 1 |
| 2 | 30 | 0.1 | air |  |
| 3 | 6.85 | 0.8 | 1.7725 / 49.61 | element 2 |
| 4 | 2.9014 | 1.66 | air |  |
| 5 | 16.25 | 0.7 | 1.7725 / 49.61 | element 3 |
| 6 | 3.806 | 0.87 | air |  |
| 7 | infinity | 5.9 | 1.5168 / 64.2 | element 4 |
| 8 | -4.573 | 1.5 | air |  |
| 9 | infinity | 4.8467 | air | stop |
| 10 | 30.5 | 1.8 | 1.84666 / 23.83 | element 5 |
| 11 | 6.9 | 3.2 | 1.5168 / 64.2 | element 6 |
| 12 | -8.1 | 0.1 | air |  |
| 13 | 17.58 | 2.4 | 1.5168 / 64.2 | element 7 |
| 14 | -15.14 | 8.4483 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.202 | mm | 0.0168 | printed | TABLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 8.4483 | mm | 0.025212 | printed | TABLE 1 in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 6 |  | -3.915 | mm | 0.0313 | printed | parameters of embodiment 1 in text.md |
| fg2 | focal length of lens group 2, surfaces 7 to 8 |  | 8.849 | mm | 0.0708 | printed | parameters of embodiment 1 in text.md |
| fg3 | focal length of lens group 3, surfaces 10 to 14 |  | 9.451 | mm | 0.0756 | printed | parameters of embodiment 1 in text.md |
| fg23 | focal length of lens groups 2 and 3 together, surfaces 7 to 14 |  | 10.285 | mm | 0.0823 | printed | parameters of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives an angle of view of about 75 degrees for the invention, not for this
  embodiment alone.
- The patent also prints the index at the g line (435.84 nm); it is in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
