# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US4690517A/embodiment-5
- source: US4690517A
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nippon Kogaku K. K. from the patent "Retrofocus type wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.5785 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.628 | 27.451 | 1.59319 / 67.9 | element 1 |
| 2 | 495.588 | 0.49 | air |  |
| 3 | 134.804 | 6.373 | 1.7495 / 35.2 | element 2 |
| 4 | 53.431 | 19.608 | air |  |
| 5 | 94.608 | 6.373 | 1.717 / 48.1 | element 3 |
| 6 | 50.49 | 18.627 | air |  |
| 7 | 377.451 | 17.157 | 1.74443 / 49.5 | element 4 |
| 8 | 53.922 | 32.353 | 1.62606 / 39.2 | element 5 |
| 9 | infinity | 0.49 | air |  |
| 10 | 168.137 | 4.902 | 1.6935 / 53.8 | element 6 |
| 11 | 72.549 | 17.157 | 1.68893 / 31.1 | element 7 |
| 12 | -514.706 | 5.882 | air |  |
| 13 | -500.351 | 11.765 | 1.56384 / 60.8 | element 8 |
| 14 | -76.961 | 17.157 | air |  |
| 15 | -100 | 20.098 | 1.7481 / 52.3 | element 9 |
| 16 | -75 | 5.392 | 1.78472 / 25.8 | element 10 |
| 17 | 248.53 | 3.922 | air |  |
| 18 | -392.157 | 11.275 | 1.67025 / 57.6 | element 11 |
| 19 | -90.686 | 0.49 | air |  |
| 20 | 357.843 | 13.235 | 1.56384 / 60.8 | element 12 |
| 21 | -132.401 | 186.05523 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 186 | mm | 0.744 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop lies directly in front of the seventh component, the cemented
  one, without a distance. Here it is put in the middle of that space.
