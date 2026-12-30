# Zoom lens, 14 elements, 72.132 to 203.786 mm, f/2.89 to 4.01

- lens: US4758073A/table-4
- source: US4758073A
- example: Table IV in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.132 to 203.786
- f_number: 2.89 to 4.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 72.132 to 203.786 mm at f/2.89 to 4.01. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d11 | d25 |
|---|---|---|---|---|---|
| 1 | 72.132 | 2.89 | 2.5 | 37.49 | 39.06314 |
| 2 | 134.911 | 3.49 | 10.692 | 15.947 | 52.5752 |
| 3 | 203.786 | 4.01 | 14.468 | 0.5 | 64.8474 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.324 | 3 | 1.785 / 26.1 | element 1 |
| 2 | 39.608 | 12 | 1.487 / 70.4 | element 2 |
| 3 | -175.64 | 0.1 | air |  |
| 4 | 61.445 | 4.3 | 1.487 / 70.4 | element 3 |
| 5 | 258.513 | d5 | air |  |
| 6 | -491.316 | 3.4 | 1.834 / 37.3 | element 4 |
| 7 | -59.685 | 1.8 | 1.773 / 49.6 | element 5 |
| 8 | 37.576 | 6.21 | air |  |
| 9 | -40.656 | 1.8 | 1.64 / 60.2 | element 6 |
| 10 | 41.069 | 4.4 | 1.805 / 25.5 | element 7 |
| 11 | 364.418 | d11 | air |  |
| 12 | 115.149 | 3.8 | 1.487 / 70.4 | element 8 |
| 13 | -135.833 | 0.1 | air |  |
| 14 | 63.229 | 3.6 | 1.589 / 61.3 | element 9 |
| 15 | 222.51 | 0.1 | air |  |
| 16 | 47.681 | 7.7 | 1.487 / 70.4 | element 10 |
| 17 | -59.094 | 2.2 | 1.805 / 25.5 | element 11 |
| 18 | 981.386 | 6.7 | air |  |
| 19 | infinity | 19.258 | air | stop |
| 20 | 251.278 | 4.1 | 1.603 / 38 | element 12 |
| 21 | -57.139 | 14.178 | air |  |
| 22 | -25.51 | 2.2 | 1.834 / 37.3 | element 13 |
| 23 | -120.287 | 0.2 | air |  |
| 24 | 321.054 | 2.4 | 1.762 / 26.6 | element 14 |
| 25 | -160.611 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.132 | mm | 0.016 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 134.911 | mm | 0.016 | printed | Table IV in text.md |
| f_3 | focal length | position 3 | 203.786 | mm | 0.016 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the lenses for a picture of 24 x 36 mm; its half diagonal is 21.6 mm.
- The indexes are printed with three decimals only. The calculated focal lengths differ from the
  printed ones by up to 0.6 percent and the image distances by up to 3.5 mm at the long end. The
  focal lengths of the three groups agree with table IX of the patent.
- The stop is a row of its own here: 6.7 mm behind surface 18.
- The first position of d11 is printed as 3.490. A digit is lost: 37.490 gives the printed focal
  length and image distance, 3.490 gives 381 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
