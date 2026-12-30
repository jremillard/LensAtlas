# Zoom lens, 8 elements, 36 to 67.9 mm, f/4.1

- lens: US4781446A/numerical-example-3
- source: US4781446A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a capability of introducing
special features into image formats". It has 8 elements with spherical surfaces only. The focal
length is 36 to 67.9 mm at f/4.1. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 6.28 | 33 | 45.22903 |
| 2 | 67.9 | 4.1 | 6.28 | 2.2 | 68.23684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.58 | 2.6 | 1.6935 / 53.2 | element 1 |
| 2 | 23.33 | 6.9 | air |  |
| 3 | 412.23 | 1.7 | 1.66672 / 48.2 | element 2 |
| 4 | 34.33 | d4 | air |  |
| 5 | 34.49 | 3.6 | 1.7552 / 27.5 | element 3 |
| 6 | 67.31 | d6 | air |  |
| 7 | 34.69 | 4.1 | 1.62299 / 58.5 | element 4 |
| 8 | -191.85 | 0.1 | air |  |
| 9 | 28.69 | 3.3 | 1.60311 / 60.7 | element 5 |
| 10 | 63.67 | 1.7 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 26.48 | 3.1 | 1.56384 / 60.7 | element 6 |
| 13 | 43.06 | 1.5 | air |  |
| 14 | -116.37 | 2.3 | 1.80518 / 25.4 | element 7 |
| 15 | 19.6 | 5.6 | air |  |
| 16 | 107.49 | 2.9 | 1.62004 / 36.3 | element 8 |
| 17 | -34.11 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 8 is printed as 191.85. Read as -191.85 both focal lengths follow to 0.1
  percent; as printed they are 61.6 and 154.7 mm.
- For a soft-focus setting the patent moves the second group: d4 = 6.82 and d6 = 0.5 mm. It is not
  part of this file.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
