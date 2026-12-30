# Zoom lens, 14 elements, 72.48 to 202.43 mm, f/2.86 to 4.14

- lens: US4758073A/table-8
- source: US4758073A
- example: Table VIII in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.48 to 202.43
- f_number: 2.86 to 4.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 72.48 to 202.43 mm at f/2.86 to 4.14. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 72.48 | 2.86 | 4.14 | 38.99 | 38.43674 |
| 2 | 134.93 | 3.67 | 10.64 | 16.259 | 54.2152 |
| 3 | 202.43 | 4.14 | 14.26 | 0.85 | 65.74348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.153 | 4.5 | 1.517 / 64.2 | element 1 |
| 2 | 577.955 | 0.1 | air |  |
| 3 | 77.955 | 9.5 | 1.589 / 61.3 | element 2 |
| 4 | -186.3 | 2.7 | 1.805 / 25.5 | element 3 |
| 5 | 293.223 | 0.1 | air |  |
| 6 | 91.444 | 5.5 | 1.517 / 64.2 | element 4 |
| 7 | -1705.019 | d7 | air |  |
| 8 | -2183.251 | 2 | 1.773 / 49.6 | element 5 |
| 9 | 35.305 | 6.795 | air |  |
| 10 | -47.951 | 2 | 1.697 / 55.5 | element 6 |
| 11 | 36.239 | 6 | 1.805 / 25.5 | element 7 |
| 12 | 348.673 | d12 | air |  |
| 13 | 75.843 | 4 | 1.77 / 46.8 | element 8 |
| 14 | -399.249 | 0.1 | air |  |
| 15 | 51.469 | 4 | 1.653 / 58.9 | element 9 |
| 16 | 322.35 | 0.1 | air |  |
| 17 | 77.23 | 7.4 | 1.487 / 70.4 | element 10 |
| 18 | -81.272 | 1.8 | 1.785 / 26.1 | element 11 |
| 19 | 81.349 | 29.293 | air |  |
| 20 | 46.199 | 4.8 | 1.497 / 68.6 | element 12 |
| 21 | -83.668 | 9.333 | air |  |
| 22 | -31.364 | 1.8 | 1.773 / 49.6 | element 13 |
| 23 | 551.639 | 3.5 | 1.785 / 25.7 | element 14 |
| 24 | -113.624 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.48 | mm | 0.016 | printed | Table VIII in text.md |
| f_2 | focal length | position 2 | 134.93 | mm | 0.016 | printed | Table VIII in text.md |
| f_3 | focal length | position 3 | 202.43 | mm | 0.016 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop 8.264 mm behind surface S20, but there the glass is only 4.8 mm thick. In
  the other tables the stop is in the long space of the third group, here behind surface 19, so S19
  may be meant; this is not proven. Surface 20 is used here.
- The text gives the lenses for a picture of 24 x 36 mm; its half diagonal is 21.6 mm.
- The indexes are printed with three decimals only. The calculated focal lengths differ from the
  printed ones by up to 1.3 percent and the image distances by up to 3.5 mm at the long end. The
  focal lengths of the three groups agree with table IX of the patent.
- Surfaces 1 and 2 are printed as "SI" and "L2".
- The table was read by an AI from the text of the patent and traced before it was taken.
