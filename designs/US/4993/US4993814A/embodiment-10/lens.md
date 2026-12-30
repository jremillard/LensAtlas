# Zoom lens, 7 elements, 9.25 to 22 mm, f/3 to 4.3

- lens: US4993814A/embodiment-10
- source: US4993814A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 22
- f_number: 3 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 9.25 to 22 mm at f/3 to 4.3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 9.25 | 3 | 26.706 | 0.01 | 14.77787 |
| 2 | 14 | 3.5 | 12.359 | 4.114 | 14.77868 |
| 3 | 22 | 4.3 | 2.2 | 11.026 | 14.77973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.781 | 1.4 | 1.713 / 53.93 | element 1 |
| 2 | 10.941 | 3.3 | air |  |
| 3 | -987.996 | 1.3 | 1.713 | element 2 |
| 4 | 16.026 | 1.2 | air |  |
| 5 | 14.563 | 3.2 | 1.70055 | element 3 |
| 6 | 52.461 | d6 | air |  |
| 7 | infinity | 1.3 | air | stop |
| 8 | 11.046 | 3.2 | 1.72 | element 4 |
| 9 | -27.865 | 1.7 | air |  |
| 10 | -11.594 | 2.8 | 1.7552 | element 5 |
| 11 | 10.875 | 1.2 | air |  |
| 12 | 25.086 | 3.5 | 1.781 | element 6 |
| 13 | -12.771 | d13 | air |  |
| 14 | infinity | 7.6 | 1.5168 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
