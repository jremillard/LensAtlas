# Endoscope objective, 9 elements, 1 mm, f/3.58

- lens: US12393014B2/embodiment-2
- source: US12393014B2
- example: Second embodiment, "Numeral Example", in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.58
- half_field_deg: 72.45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, imaging
unit, endoscope and endoscope apparatus". It has 9 elements with spherical surfaces only. The focal
length is 1 mm at f/3.58, with a half field of 72.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.49 | 1.883 / 40.76 | element 1 |
| 2 | 1.812 | 0.79 | air |  |
| 3 | infinity | 0.84 | 1.521 / 65.12 | plane plate |
| 4 | infinity | 0.34 | air |  |
| 5 | -4.881 | 0.56 | 1.883 / 40.76 | element 2 |
| 6 | 1.866 | 2.13 | 1.84666 / 23.78 | element 3 |
| 7 | 77.332 | 0.47 | air |  |
| 8 | 2.01 | 0.81 | 1.48749 / 70.23 | element 4 |
| 9 | 2.149 | 1.43 | air |  |
| 10 | 3.354 | 1.13 | 1.64769 / 33.79 | element 5 |
| 11 | -1.665 | 0.32 | 2.0033 / 28.27 | element 6 |
| 12 | -9.987 | 0.04 | air |  |
| 13 | infinity | 0.56 | air | stop |
| 14 | 512.363 | 0.95 | 1.69895 / 30.13 | element 7 |
| 15 | -3.552 | 0.36 | air |  |
| 16 | 9.128 | 0.94 | 1.48749 / 70.23 | element 8 |
| 17 | -2.18 | 0.39 | 1.92286 / 18.9 | element 9 |
| 18 | -4.093 | 4.59 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Various data of the Numeral Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.59 | mm | 0.06 | printed | Various data of the Numeral Example in text.md |
| length | distance from surface 1 to the image |  | 17.15 | mm | 0.02 | printed | Various data of the Numeral Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the number 8 as the radius of surfaces 1, 3 and 4. It is the sign for infinity,
  misread: only with plane faces the focal length of 1.00 follows.
- The spaces d7 and d9 are called variable, but only one value is printed for each.
- Behind the lens stands a prism that splits the light into two images. It is not in the table: the
  image distance is that in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
