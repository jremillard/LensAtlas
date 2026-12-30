# Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8

- lens: US4523813A/embodiment-4
- source: US4523813A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 36 to 67.9 mm at f/2.8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.93 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d17 |
|---|---|---|---|
| 1 | 36 | 50.771 | 45.49852 |
| 2 | 67.9 | 1.057 | 66.26731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.032 | 2.37 | 1.72 / 50.25 | element 1 |
| 2 | 28.635 | 9.8 | air |  |
| 3 | -123.743 | 1.71 | 1.757 / 47.87 | element 2 |
| 4 | 70.097 | 2.91 | air |  |
| 5 | 55.979 | 6 | 1.8044 / 39.58 | element 3 |
| 6 | -230.909 | d6 | air |  |
| 7 | 156.575 | 5.5 | 1.62041 / 60.27 | element 4 |
| 8 | -207.315 | 0.1 | air |  |
| 9 | 36.804 | 3.86 | 1.62041 / 60.27 | element 5 |
| 10 | 213.479 | 3.38 | air |  |
| 11 | 36.804 | 7.5 | 1.62041 / 60.27 | element 6 |
| 12 | -45.12 | 1.51 | 1.757 / 47.87 | element 7 |
| 13 | 129.016 | 3.62 | air |  |
| 14 | 3329.514 | 1.48 | 1.7847 / 26.22 | element 8 |
| 15 | 24.486 | 5.5 | air |  |
| 16 | -612.618 | 4.34 | 1.8044 / 39.58 | element 9 |
| 17 | -42.041 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | Embodiment 4 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | -76.541 | mm | 0.3062 | printed | lens table of Embodiment 4 in text.md |
| f_g2 | focal length, surfaces 7 to 17 |  | 49.856 | mm | 0.1994 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints of the description are corrected here. The thickness of surface 10 is 3.38, as the
  claims print it; the description has 3.83. The thickness of surface 15 is 5.5; the description has
  24.486, which is the radius of the next surface. This thickness is calculated from the printed
  focal length of the rear group, 49.856, which then follows exactly.
- The radius of surface 14 is printed as "33.29.514". It is read as 3329.514.
- The table was read by an AI from the text of the patent and traced before it was taken.
