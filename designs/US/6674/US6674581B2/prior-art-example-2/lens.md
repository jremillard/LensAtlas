# Zoom lens, 14 elements, 12.5 to 75 mm, f/1.65 to 1.66

- lens: US6674581B2/prior-art-example-2
- source: US6674581B2
- example: Table 3, Prior Art Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12.5 to 75
- f_number: 1.65 to 1.66
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 12.5 to 75 mm at f/1.65 to 1.66. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|
| 1 | 12.5 | 1.65 | 1.221 | 28.675 | 4.288 | -0.001219054 |
| 2 | 75 | 1.66 | 30.571 | 3.127 | 0.485 | -0.0007612559 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.143 | 1.739 | 1.79191 / 25.5 | element 1 |
| 2 | 47.046 | 8.79 | 1.59143 / 61 | element 2 |
| 3 | -127.845 | 0.098 | air |  |
| 4 | 36.375 | 4.883 | 1.59143 / 61 | element 3 |
| 5 | 74.271 | d5 | air |  |
| 6 | 100.166 | 0.801 | 1.72341 / 50.1 | element 4 |
| 7 | 17.576 | 4.835 | air |  |
| 8 | -21.703 | 0.801 | 1.72341 / 50.1 | element 5 |
| 9 | 19.417 | 3.78 | 1.81262 / 25.3 | element 6 |
| 10 | -237.68 | d10 | air |  |
| 11 | -33.107 | 0.801 | 1.72794 / 37.7 | element 7 |
| 12 | -334.076 | d12 | air |  |
| 13 | 112.912 | 5.411 | 1.70558 / 40.9 | element 8 |
| 14 | -30.76 | 1.807 | air |  |
| 15 | infinity | 1.66 | air | stop |
| 16 | 50.604 | 4.542 | 1.62508 / 52.8 | element 9 |
| 17 | -75.801 | 2.149 | air |  |
| 18 | -27.512 | 1.465 | 1.81262 / 25.3 | element 10 |
| 19 | -152.164 | 0.098 | air |  |
| 20 | 24.115 | 5.762 | 1.64128 / 55.2 | element 11 |
| 21 | -320.217 | 12.736 | air |  |
| 22 | -62.407 | 1.27 | 1.81262 / 25.3 | element 12 |
| 23 | 17.953 | 1.465 | air |  |
| 24 | 46.397 | 3.907 | 1.64128 / 55.2 | element 13 |
| 25 | -25.769 | 0.098 | air |  |
| 26 | 16.223 | 3.125 | 1.62409 / 36.1 | element 14 |
| 27 | 72.764 | 12.32 | air |  |
| 28 | infinity | 5 | 1.51824 / 63.9 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.5 | mm | 0.05 | printed | Table 3, Prior Art Example 2 in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Table 3, Prior Art Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the state of the art.
- The screen size is printed as 11.0 mm across the diagonal. The stop has a diameter of 19.613 mm
  when fully open.
- The table was read by an AI from the text of the patent and traced before it was taken.
