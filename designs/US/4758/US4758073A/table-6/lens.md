# Zoom lens, 13 elements, 73.7 to 197.44 mm, f/2.9 to 4.1

- lens: US4758073A/table-6
- source: US4758073A
- example: Table VI in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 73.7 to 197.44
- f_number: 2.9 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 73.7 to 197.44 mm at f/2.9 to 4.1. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d11 | d23 |
|---|---|---|---|---|---|
| 1 | 73.7 | 2.9 | 4.17 | 36.92 | 37.80296 |
| 2 | 133.61 | not given | 11.92 | 15.79 | 49.2146 |
| 3 | 197.44 | 4.1 | 15.42 | 0.5 | 59.69907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.608 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 39.733 | 11.7 | 1.487 / 70.4 | element 2 |
| 3 | -191.098 | 0.1 | air |  |
| 4 | 64.318 | 4.6 | 1.487 / 70.4 | element 3 |
| 5 | 361.085 | d5 | air |  |
| 6 | -477.713 | 2.5 | 1.785 / 26.1 | element 4 |
| 7 | -135.642 | 1.8 | 1.773 / 49.6 | element 5 |
| 8 | 38.56 | 5.9 | air |  |
| 9 | -42.385 | 2 | 1.64 / 60.2 | element 6 |
| 10 | 38.063 | 5.3 | 1.785 / 25.7 | element 7 |
| 11 | 351.153 | d11 | air |  |
| 12 | 124.387 | 3.9 | 1.487 / 70.4 | element 8 |
| 13 | -142.452 | 0.1 | air |  |
| 14 | 68.977 | 3.9 | 1.487 / 70.4 | element 9 |
| 15 | infinity | 0.1 | air |  |
| 16 | 53.977 | 8.3 | 1.487 / 70.4 | element 10 |
| 17 | -50.419 | 1.8 | 1.785 / 26.1 | element 11 |
| 18 | -3696.262 | 17.96 | air |  |
| 19 | infinity | 1.426 | air | stop |
| 20 | 388.069 | 12.932 | 1.648 / 33.8 | element 12 |
| 21 | -61.324 | 18.143 | air |  |
| 22 | -26.2 | 1.5 | 1.806 / 40.7 | element 13 |
| 23 | -63.333 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73.7 | mm | 0.016 | printed | Table VI in text.md |
| f_2 | focal length | position 2 | 133.61 | mm | 0.016 | printed | Table VI in text.md |
| f_3 | focal length | position 3 | 197.44 | mm | 0.016 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the lenses for a picture of 24 x 36 mm; its half diagonal is 21.6 mm.
- The indexes are printed with three decimals only. The calculated focal lengths differ from the
  printed ones by up to 1.4 percent and the image distances by up to 3.5 mm at the long end. The
  focal lengths of the three groups agree with table IX of the patent.
- The stop is a row of its own here: 17.96 mm behind surface 18.
- The table leaves out the index of the fifth element; 1.773/49.6 is printed in claim 9. The Abbe
  number of the first element is printed as 2.55 instead of 25.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
