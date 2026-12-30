# Zoom lens, 16 elements, 25.5 to 124 mm, f/3.8 to 4.6

- lens: US4256381A/table-vii
- source: US4256381A
- example: TABLE VII in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 124
- f_number: 3.8 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 25.5 to 124 mm at f/3.8 to 4.6. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d14 | d19 | d28 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.8 | 1 | 11.328 | 26.532 | 39.97413 |
| 2 | 40 | 4.3 | 9.993 | 6.959 | 15.013 | 51.20186 |
| 3 | 85 | 4.5 | 30.52 | 3.333 | 3.717 | 57.2837 |
| 4 | 124 | 4.6 | 35.169 | 0.292 | 0.5 | 67.34683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.69 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 46.13 | 0.4 | air |  |
| 3 | 46.01 | 13.33 | 1.487 / 70.4 | element 2 |
| 4 | -487.79 | 0.1 | air |  |
| 5 | 44.75 | 6.94 | 1.806 / 40.7 | element 3 |
| 6 | 145.88 | d6 | air |  |
| 7 | 106.19 | 2 | 1.847 / 23.8 | element 4 |
| 8 | -73.61 | 1.5 | 1.834 / 37.3 | element 5 |
| 9 | 12.93 | 5.26 | air |  |
| 10 | -49.58 | 2 | 1.835 / 43 | element 6 |
| 11 | 39.03 | 0.2 | air |  |
| 12 | 21.94 | 14.07 | 1.717 / 29.5 | element 7 |
| 13 | -13.02 | 2 | 1.806 / 40.1 | element 8 |
| 14 | 584.71 | d14 | air |  |
| 15 | infinity | 2.05 | air | stop |
| 16 | 31.39 | 1.5 | 1.805 / 25.5 | element 9 |
| 17 | 23.71 | 1.58 | air |  |
| 18 | 31.06 | 4.55 | 1.487 / 70.4 | element 10 |
| 19 | -51.85 | d19 | air |  |
| 20 | 43.25 | 6 | 1.487 / 70.4 | element 11 |
| 21 | -70.85 | 0.2 | air |  |
| 22 | 27.36 | 10 | 1.487 / 70.4 | element 12 |
| 23 | -43.76 | 2 | 1.541 / 47.2 | element 13 |
| 24 | 23.42 | 2 | air |  |
| 25 | 45.83 | 2.05 | 1.786 / 43.9 | element 14 |
| 26 | 16.77 | 11 | 1.511 / 60.5 | element 15 |
| 27 | -18.3 | 2 | 1.806 / 40.7 | element 16 |
| 28 | -52.02 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.33 | printed | TABLE VII in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE VII in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.1 | printed | TABLE VII in text.md |
| f_4 | focal length | position 4 | 124 | mm | 1.61 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 38.5, 50.6, 56.6, 66.4 mm. The table gives 40.0, 51.2, 57.3,
  67.3 mm. The paraxial values are used here.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
