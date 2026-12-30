# Telephoto lens with internal focusing, 12 elements, 300 mm, f/2.85

- lens: US6927926B2/embodiment-1
- source: US6927926B2
- example: Numerical Data 1 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 261.86 to 299.93
- f_number: 2.85
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Corporation from the patent "Telephoto lens and telephoto lens apparatus
having the same". It has 12 elements with spherical surfaces only. The focal length is 261.86 to
299.93 mm at f/2.85, with a half field of 2.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the calculated image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 299.93 | infinity | 2.85 | 2.1 | 63.4367 | 24.9984 | 10.611 | 98.51788 |
| 2 | 261.86 | 2045.7 | not given | not given | 88.3722 | 0.06286 | 15.9865 | 93.11701 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.2379 | 5 | 1.68893 / 31.07 | element 1 |
| 2 | 148 | 0.5 | air |  |
| 3 | 140.4975 | 17 | 1.497 / 81.61 | element 2 |
| 4 | -395.6516 | 1.3623 | air |  |
| 5 | 158.1253 | 15.5797 | 1.497 / 81.61 | element 3 |
| 6 | 1387.1079 | 3.2209 | air |  |
| 7 | -526.0821 | 7.4367 | 1.834 / 37.16 | element 4 |
| 8 | -11440 | d8 | air |  |
| 9 | -626.9255 | 10 | 1.84666 / 23.78 | element 5 |
| 10 | -124.2513 | 3.7428 | 1.6134 / 44.27 | element 6 |
| 11 | -590.4502 | 6.0619 | air |  |
| 12 | -215.486 | 4.1957 | 1.6968 / 55.53 | element 7 |
| 13 | 103.4939 | d13 | air |  |
| 14 | 84.7418 | 4.5793 | 1.68893 / 31.07 | element 8 |
| 15 | 56.0348 | 12 | 1.497 / 81.54 | element 9 |
| 16 | -131.4268 | d16 | air |  |
| 17 | infinity | 5.2726 | air | stop |
| 18 | -86.566 | 5 | 1.56732 / 42.82 | element 10 |
| 19 | 80.5755 | 8 | 1.8061 / 40.92 | element 11 |
| 20 | -156.6797 | 5 | air |  |
| 21 | 61.802 | 5 | 1.6968 / 55.53 | element 12 |
| 22 | 40.966 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 299.93 | mm | 1.2 | printed | Numerical Data 1 in text.md |
| magnification_2 | magnification | position 2 | -0.16 |  | 0.002 | printed | Numerical Data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no glass behind surface 19. Used here: 1.80610 / 40.92, as for the same lens in
  the other two embodiments. Then the focal length and the near magnification come out as printed,
  and the light is sharp.
- Position 2 is the near setting. The printed distance is that from the object to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
