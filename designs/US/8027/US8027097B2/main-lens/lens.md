# Telephoto lens, 14 elements, 299.99 mm, f/2.99

- lens: US8027097B2/main-lens
- source: US8027097B2
- example: Main Lens System, table 1, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 299.99
- f_number: 2.99
- half_field_deg: 4.13
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Canon from the patent "Rear attachment lens and image-forming optical
system using the same". The patent tests its extenders with it. It has 14 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.13 degrees.
- Image plane: the last thickness is calculated, see the notes.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.921 | 17 | 1.49700 / 81.5 | element 1 |
| 2 | -287.346 | 0.15 | air |  |
| 3 | 107.686 | 12 | 1.43387 / 95.1 | element 2 |
| 4 | 948.608 | 4.36 | air |  |
| 5 | -337.599 | 4.5 | 1.77250 / 49.6 | element 3 |
| 6 | 151.227 | 14.92 | air |  |
| 7 | 82.152 | 15 | 1.49700 / 81.5 | element 4 |
| 8 | 9334.428 | 0.15 | air |  |
| 9 | 52.124 | 5 | 1.58144 / 40.8 | element 5 |
| 10 | 43.474 | 34 | air |  |
| 11 | 214.749 | 3.99 | 1.84666 / 23.8 | element 6 |
| 12 | -590.486 | 0.58 | air |  |
| 13 | -509.687 | 2.2 | 1.88300 / 40.8 | element 7 |
| 14 | 70.924 | 22.54 | air |  |
| 15 | infinity | 7.64 | air | stop |
| 16 | 139.913 | 1.8 | 1.84666 / 23.8 | element 8 |
| 17 | 40.306 | 8.7 | 1.81600 / 46.6 | element 9 |
| 18 | -250.105 | 1 | air |  |
| 19 | 63.188 | 5 | 1.84666 / 23.8 | element 10 |
| 20 | -180.442 | 1.7 | 1.75500 / 52.3 | element 11 |
| 21 | 35.743 | 5.52 | air |  |
| 22 | -93.126 | 1.65 | 1.83481 / 42.7 | element 12 |
| 23 | 83.876 | 2.5 | air |  |
| 24 | 106.897 | 4.7 | 1.72916 / 54.7 | element 13 |
| 25 | -211.862 | 2.64 | air |  |
| 26 | 54.058 | 6 | 1.48749 / 70.2 | element 14 |
| 27 | 259.048 | 10 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 | filter |
| 29 | infinity | 69.55 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 299.99 | mm | 1.2 | printed | lens table of Main Lens System, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the glass of surfaces 17 and 22. The focal length and the place of the image
  that the four extenders need (69.55 mm behind the last surface) give two conditions. Of all pairs
  of 50 common glasses, 1.81600 with 1.83481 meets both: 299.98 mm and 69.56 mm. The lens is sharp
  to 0.005 mm with them. The Abbe numbers 46.6 and 42.7 are those of these glasses.
- The radius of surface 25 is printed as 211.862 here and as -211.862 in the sister patent
  US8223436B2, table 6. With the negative one the lens works, so it is used.
- The back focus is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
