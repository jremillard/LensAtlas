# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US4690517A/embodiment-4
- source: US4690517A
- example: Embodiment 4, in text.md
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
- Stop: 6.6175 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.079 | 24.51 | 1.6228 / 57 | element 1 |
| 2 | 509.128 | 0.49 | air |  |
| 3 | 135.784 | 5.882 | 1.78472 / 25.8 | element 2 |
| 4 | 54.412 | 18.137 | air |  |
| 5 | 94.921 | 5.882 | 1.713 / 54 | element 3 |
| 6 | 50.735 | 18.137 | air |  |
| 7 | 357.843 | 15.686 | 1.74 / 28.3 | element 4 |
| 8 | -117.647 | 6.863 | 1.76684 / 46.8 | element 5 |
| 9 | 54.902 | 24.51 | 1.64831 / 33.8 | element 6 |
| 10 | 4411.767 | 0.49 | air |  |
| 11 | 160.784 | 16.176 | 1.68893 / 31.1 | element 7 |
| 12 | -441.177 | 7.353 | air |  |
| 13 | -418.058 | 16.176 | 1.62041 / 60.3 | element 8 |
| 14 | -82.787 | 13.235 | air |  |
| 15 | -111.765 | 23.039 | 1.77279 / 49.4 | element 9 |
| 16 | -79.902 | 6.863 | 1.78472 / 25.8 | element 10 |
| 17 | 256.373 | 3.922 | air |  |
| 18 | -367.647 | 10.784 | 1.62041 / 60.4 | element 11 |
| 19 | -84.101 | 0.49 | air |  |
| 20 | 563.726 | 13.725 | 1.62041 / 60.4 | element 12 |
| 21 | -149.932 | 185.468024 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 185.5 | mm | 0.742 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop lies directly in front of the seventh component, the cemented
  one, without a distance. Here it is put in the middle of that space.
