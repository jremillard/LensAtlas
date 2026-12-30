# Zoom lens, 21 elements, 9.5 to 185.25 mm, f/2 to 2.85

- lens: US6965481B2/embodiment-2
- source: US6965481B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 185.25
- f_number: 2 to 2.85
- half_field_deg: 30.05 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing system". It has
21 elements with spherical surfaces only. The focal length is 9.5 to 185.25 mm at f/2 to 2.85, with
a half field of 30.05 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 2 | 30.05 | 1.08 | 53.75 | 5.1 | 8.713413 |
| 2 | not given | not given | not given | 36.03 | 13.79 | 10.11 | 8.712676 |
| 3 | 185.25 | 2.85 | 1.7 | 52.46 | 6.32 | 1.15 | 8.686527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 622.723 | 2.2 | 1.76168 / 27.5 | element 1 |
| 2 | 77.855 | 12.34 | 1.48915 / 70.2 | element 2 |
| 3 | -323.998 | 7.78 | air |  |
| 4 | 86.923 | 8.56 | 1.62032 / 63.4 | element 3 |
| 5 | -1529.464 | 0.15 | air |  |
| 6 | 64.688 | 6.06 | 1.73234 / 54.7 | element 4 |
| 7 | 134.784 | d7 | air |  |
| 8 | 111.445 | 0.8 | 1.88814 / 40.8 | element 5 |
| 9 | 16.812 | 4.65 | air |  |
| 10 | -47.842 | 0.7 | 1.82017 / 46.6 | element 6 |
| 11 | 33.779 | 2.24 | air |  |
| 12 | 28.944 | 5.2 | 1.81264 / 25.4 | element 7 |
| 13 | -29.192 | 0.54 | air |  |
| 14 | -24.664 | 0.7 | 1.79196 / 47.4 | element 8 |
| 15 | 132.572 | d15 | air |  |
| 16 | -28.806 | 0.75 | 1.74679 / 49.3 | element 9 |
| 17 | 37.218 | 3.81 | 1.85501 / 23.9 | element 10 |
| 18 | 449.023 | d18 | air |  |
| 19 | infinity | 1.4 | air | stop |
| 20 | -1109.872 | 4.46 | 1.6734 / 47.2 | element 11 |
| 21 | -30.372 | 0.2 | air |  |
| 22 | 104.731 | 6.31 | 1.48915 / 70.2 | element 12 |
| 23 | -26.574 | 1.2 | 1.83932 / 37.2 | element 13 |
| 24 | -74.569 | 30 | air |  |
| 25 | 170.165 | 3.69 | 1.48915 / 70.2 | element 14 |
| 26 | -86.018 | 2.5 | air |  |
| 27 | 46.559 | 4.04 | 1.69979 / 55.5 | element 15 |
| 28 | 178.87 | 5 | air |  |
| 29 | -66.299 | 1.2 | 1.88815 / 40.8 | element 16 |
| 30 | 151.817 | 7.03 | 1.48915 / 70.2 | element 17 |
| 31 | -37.731 | 0.15 | air |  |
| 32 | 74.679 | 1.2 | 1.80642 / 35 | element 18 |
| 33 | 28.773 | 4.28 | air |  |
| 34 | 78.908 | 8.64 | 1.52033 / 58.9 | element 19 |
| 35 | -20.059 | 1.2 | 1.88615 / 40.8 | element 20 |
| 36 | -66.519 | 4.03 | air |  |
| 37 | 1248.781 | 4.71 | 1.66152 / 50.9 | element 21 |
| 38 | -35.175 | 4 | air |  |
| 39 | infinity | 30 | 1.60718 / 38 |  |
| 40 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 185.25 | mm | 0.741 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Misprint corrected: the radius of surface 14 is printed as 24.664 and taken as -24.664. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Index: the patent says that the index is at the d line, but its glasses are known glasses that
  have this index at the e line (546.1 nm), and none fits the d line. For example, 1.76168 / 27.5 is
  the glass with 1.75520 at the d line. So the line named in the patent is probably wrong. The file
  keeps the d line, as the patent says.
