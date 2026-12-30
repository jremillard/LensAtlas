# Zoom projection lens, 17 elements, 28.93 to 38.53 mm, f/2.4

- lens: US7317582B2/example-6
- source: US7317582B2
- example: Working Example 6 (Table 13) in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.93 to 38.526
- f_number: 2.4
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 17 elements with spherical surfaces only. The focal length is 28.93 to 38.53 mm at
f/2.4, with a half field of 30.9 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 | d27 | d35 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.93 | 2.4 | 30.9 | 48.7 | 11 | 3.3 | 15.5 | 4.671584 |
| 2 | 38.526 | not given | not given | 6.1 | 9.4 | 4.95 | 23.4 | 3.622162 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.25 | 3.4 | 1.78472 / 25.72 | element 1 |
| 2 | 62.092 | 8.7 | air |  |
| 3 | 102.718 | 13.7 | 1.58913 / 61.25 | element 2 |
| 4 | -412.312 | 0.8 | air |  |
| 5 | 90.301 | 2.6 | 1.497 / 81.61 | element 3 |
| 6 | 37.482 | 15.6 | air |  |
| 7 | -153.337 | 2.1 | 1.497 / 81.61 | element 4 |
| 8 | 58.722 | 7.3 | air |  |
| 9 | 337.645 | 2.1 | 1.497 / 81.61 | element 5 |
| 10 | 76.109 | 0.9 | air |  |
| 11 | 57.062 | 7.3 | 1.71736 / 29.5 | element 6 |
| 12 | 187.32 | d12 | air |  |
| 13 | 58.649 | 2.7 | 1.883 / 40.8 | element 7 |
| 14 | 35.295 | 23.7 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 216.102 | 4.5 | 1.71736 / 29.5 | element 8 |
| 17 | -84.45 | 15.8 | air |  |
| 18 | -53.73 | 10.2 | 1.56883 / 56.04 | element 9 |
| 19 | -39.951 | d19 | air |  |
| 20 | -44.802 | 2.7 | 1.835 / 42.98 | element 10 |
| 21 | -477.367 | 4.1 | air |  |
| 22 | -144.976 | 9 | 1.497 / 81.61 | element 11 |
| 23 | -55.671 | 0.5 | air |  |
| 24 | 789.245 | 5.9 | 1.497 / 81.61 | element 12 |
| 25 | -90.97 | 0.3 | air |  |
| 26 | 72.267 | 11.3 | 1.4565 / 90.27 | element 13 |
| 27 | -217.365 | d27 | air |  |
| 28 | 752.473 | 2.8 | 1.834 / 37.34 | element 14 |
| 29 | 60.655 | 4.7 | air |  |
| 30 | 287.456 | 7.8 | 1.497 / 81.61 | element 15 |
| 31 | -85.523 | 4.9 | air |  |
| 32 | -45.608 | 2.6 | 1.834 / 37.34 | element 16 |
| 33 | -55.469 | 0.7 | air |  |
| 34 | 166.87 | 10.4 | 1.4565 / 90.27 | element 17 |
| 35 | -72.557 | d35 | air |  |
| 36 | infinity | 91.5 | 1.5168 / 64.17 | glass block for the prism |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.93 | mm | 0.116 | printed | Working Example 6 (Table 13) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 22: the patent prints 144.976, used is -144.976. With the printed sign the focal length is
  22.0 instead of 28.93 and the picture is not sharp. With minus the focal length is 28.91, f/f3 of
  the third group is 0.245 as printed, and the rays are sharp over the whole field.
- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
