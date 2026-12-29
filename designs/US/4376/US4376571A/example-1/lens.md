# Camera lens, 5 elements, 100 mm, f/1.8

- lens: US4376571A/example-1
- source: US4376571A
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic small size objective". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of
22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9.134 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.583 | 8.573 | 1.8061 / 40.9 | element 1 |
| 2 | 366.202 | 0.31 | air |  |
| 3 | 35.5245 | 6.151 | 1.804 / 46.6 | element 2 |
| 4 | 54.1095 | 4.167 | air |  |
| 5 | 107.959 | 2.171 | 1.80518 / 25.4 | element 3 |
| 6 | 27.4583 | 18.268 | air |  |
| 7 | -29.4554 | 4.942 | 1.84666 / 23.9 | element 4 |
| 8 | -40.447 | 0.271 | air |  |
| 9 | -602.818 | 8.281 | 1.804 / 46.6 | element 5 |
| 10 | -48.164 | 71.549621 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the surfaces R6 and R7. The middle of the space is taken.
