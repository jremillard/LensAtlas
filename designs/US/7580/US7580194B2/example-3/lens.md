# Zoom projection lens, 9 elements, 20.36 to 24.39 mm, f/2.6 to 2.62

- lens: US7580194B2/example-3
- source: US7580194B2
- example: Example 3 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.36 to 24.39
- f_number: 2.6 to 2.62
- half_field_deg: 28.91 to 24.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Hon Hai for a projector. The rows run from the screen side to the display.
It has 9 elements with spherical surfaces only. The focal length is 20.36 to 24.39 mm at f/2.6 to
2.62, with a half field of 28.91 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d8 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 20.36 | 5000 | 2.6 | 28.91 | 11.21369 | 22.67 | 0.0686552 |
| 2 | 24.39 | 5000 | 2.62 | 24.54 | 3.715894 | 25.6951 | 0.06186808 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.25 | 3.411 | 1.744 / 44.8504 | element 1 |
| 2 | 287.724 | 0.17 | air |  |
| 3 | 52.611 | 4.564 | 1.5156 / 56.8435 | element 2 |
| 4 | 15.069 | 8.849 | air |  |
| 5 | -83.909 | 1.5 | 1.5186 / 55.7539 | element 3 |
| 6 | 24.937 | 4.564 | air |  |
| 7 | 25.01 | 3.269 | 1.6444 / 55.9987 | element 4 |
| 8 | 50.419 | d8 | air |  |
| 9 | 63.44 | 3.286 | 1.6457 / 55.7884 | element 5 |
| 10 | -76.309 | 0.17 | air |  |
| 11 | 20.649 | 3.413 | 1.6204 / 60.3236 | element 6 |
| 12 | 74.946 | 7.751 | air |  |
| 13 | infinity | 1.069 | air | stop |
| 14 | -23.785 | 2.57 | 1.7552 / 27.5795 | element 7 |
| 15 | 27.534 | 0.758 | air |  |
| 16 | -270.785 | 3.711 | 1.6672 / 52.6547 | element 8 |
| 17 | -20.648 | 0.17 | air |  |
| 18 | 31.581 | 2.991 | 1.6361 / 57.3858 | element 9 |
| 19 | -50.572 | d19 | air |  |
| 20 | infinity | 1.05 | 1.5069 / 63.12827 | glass block or cover glass |
| 21 | infinity | 1.85 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.36 | mm | 0.0814 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 24.39 | mm | 0.0976 | printed | Example 3 in text.md |
| f_1_8 | focal length of surfaces 1 to 8 alone | position 1 | -35.337 | mm | 0.141 | printed | Example 3 in text.md |
| f_9_19 | focal length of surfaces 9 to 19 alone | position 1 | 26.1405 | mm | 0.105 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns of index and Abbe number are mixed up in the patent: numbers such as 44.8504 stand
  under Nd. All orders were tried. Only the one used here gives the printed focal lengths of the
  whole lens at both ends and of both groups to 0.4 %, keeps the image in place, and is sharp over
  the field.
- Which Abbe number belongs to which index was decided by the pairs of the table and is less
  certain.
- Table 1 of the patent (example 1) prints the numbers of this lens again.
- The distance of the screen is not printed. Used is 5 m: there the image lies at the same place for
  both ends of the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
