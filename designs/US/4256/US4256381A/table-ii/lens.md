# Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 4

- lens: US4256381A/table-ii
- source: US4256381A
- example: TABLE II in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.6 to 87
- f_number: 2.9 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 28.6 to 87 mm at f/2.9 to 4. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d16 | d26 |
|---|---|---|---|---|---|---|
| 1 | 28.6 | 2.9 | 0.8 | 15.1 | 16.4 | 42.30991 |
| 2 | 40 | 3.2 | 10.6 | 10.4 | 11.3 | 47.32008 |
| 3 | 55 | 3.5 | 19 | 6.7 | 6.6 | 51.98318 |
| 4 | 87 | 4 | 29.8 | 1.8 | 0.8 | 57.60336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 649.67 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 57.37 | 1.8 | air |  |
| 3 | 58.75 | 8.7 | 1.7 / 47.8 | element 2 |
| 4 | -237.36 | 0.15 | air |  |
| 5 | 52.91 | 4.3 | 1.834 / 37.3 | element 3 |
| 6 | 120.92 | d6 | air |  |
| 7 | 70.22 | 2 | 1.805 / 25.5 | element 4 |
| 8 | 17.07 | 5.1 | air |  |
| 9 | -64.49 | 2 | 1.589 / 61.3 | element 5 |
| 10 | 25.54 | 0.5 | air |  |
| 11 | 22.97 | 7.17 | 1.699 / 30.1 | element 6 |
| 12 | -18.35 | 1.5 | 1.804 / 46.5 | element 7 |
| 13 | 158.15 | d13 | air |  |
| 14 | infinity | 1.3 | air | stop |
| 15 | 61.35 | 2.23 | 1.723 / 38 | element 8 |
| 16 | -697.26 | d16 | air |  |
| 17 | 31.91 | 4.79 | 1.658 / 57.3 | element 9 |
| 18 | -40.93 | 0.6 | air |  |
| 19 | -28.41 | 13.3 | 1.593 / 35.5 | element 10 |
| 20 | 40.69 | 2.84 | air |  |
| 21 | -65.65 | 3 | 1.583 / 46.5 | element 11 |
| 22 | -27.15 | 0.2 | air |  |
| 23 | 50.97 | 7.25 | 1.517 / 52.2 | element 12 |
| 24 | -23.28 | 1.79 | air |  |
| 25 | -20.86 | 1.6 | 1.847 / 23.8 | element 13 |
| 26 | -56.24 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.37 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.71 | printed | TABLE II in text.md |
| f_4 | focal length | position 4 | 87 | mm | 1.13 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 42.5, 47.8, 52.8, 59.3 mm. The table gives 42.3, 47.3, 52.0,
  57.6 mm. The paraxial values are used here.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The printed image distances belong to a near object. The patent says that the lenses of tables I
  to III are focused at a magnification of 1:50 there. That makes the image distance longer by about
  f/50, which explains the difference: 42.9, 48.1, 53.1 and 59.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
