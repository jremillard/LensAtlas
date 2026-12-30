# Zoom lens, 10 elements, 80.017 to 200.044 mm, f/4.5

- lens: US4394072A/table-iv
- source: US4394072A
- example: TABLE IVA and TABLE IVB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.017 to 200.044
- f_number: 4.5
- half_field_deg: 14 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 80.02 to
200 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: between surfaces 14 and 15, in the middle of the space. The text puts the iris between these
  two lenses.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 80.017 | 4.5 | 14 | 2.538 | 17.752 | 34.988 | 76.56 |
| 2 | 135.02 | 4.5 | not given | 31.234 | 4 | 20.043 | 76.56 |
| 3 | 200.044 | 4.5 | 5.7 | 45.463 | 8.315 | 1.5 | 76.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.993 | 3.5 | 1.785 / 25.7 | element 1 |
| 2 | 53.332 | 0.506 | air |  |
| 3 | 52.534 | 8 | 1.517 / 64.2 | element 2 |
| 4 | -689.814 | 0.35 | air |  |
| 5 | 127.303 | 4 | 1.517 / 64.2 | element 3 |
| 6 | 296.8 | d6 | air |  |
| 7 | -136.062 | 1.5 | 1.517 / 64.2 | element 4 |
| 8 | 72.268 | d8 | air |  |
| 9 | -110.011 | 1.5 | 1.72 / 50.3 | element 5 |
| 10 | 25.693 | 4 | 1.762 / 26.6 | element 6 |
| 11 | 108.283 | d11 | air |  |
| 12 | 32.691 | 8 | 1.531 / 62.1 | element 7 |
| 13 | -24.326 | 1.5 | 1.785 / 25.7 | element 8 |
| 14 | -116.54 | 13.483 | air |  |
| 15 | 161.822 | 5.446 | 1.785 / 25.7 | element 9 |
| 16 | -42.92 | 9.919 | air |  |
| 17 | -23.606 | 1.5 | 1.785 / 25.7 | element 10 |
| 18 | -81.128 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.017 | mm | 0.32 | printed | TABLE IVA and TABLE IVB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 76.56 | mm | 0.65 | printed | TABLE IVA and TABLE IVB in text.md |
| f_2 | focal length | position 2 | 135.02 | mm | 0.54 | printed | TABLE IVA and TABLE IVB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 76.56 | mm | 0.65 | printed | TABLE IVA and TABLE IVB in text.md |
| f_3 | focal length | position 3 | 200.044 | mm | 0.8 | printed | TABLE IVA and TABLE IVB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 76.56 | mm | 0.65 | printed | TABLE IVA and TABLE IVB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 54.419. Used here: 45.463. With it the
  three spaces add up to 55.278 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 54.419 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
