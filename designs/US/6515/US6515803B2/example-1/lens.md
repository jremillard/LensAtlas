# Zoom projection lens, 13 elements, 29 to 40 mm, f/1.63 to 1.5

- lens: US6515803B2/example-1
- source: US6515803B2
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 40
- f_number: 1.63 to 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 29 to 40 mm at f/1.63 to 1.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d11 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 1.63 | 5.829 | 0.3 | 23.958 | 1.236 | 2.602 | 7.032956 |
| 2 | 35 | not given | 9.91 | 6.226 | 13.951 | 0.853 | 2.984 | 7.122195 |
| 3 | 29 | 1.5 | 17.311 | 11.994 | 0.782 | 0.818 | 3.019 | 7.106118 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.003 | 2.5 | 1.618 / 63.39 | element 1 |
| 2 | 42.883 | 11.333 | air |  |
| 3 | -96.953 | 2.5 | 1.5168 / 64.2 | element 2 |
| 4 | 125.189 | d4 | air |  |
| 5 | -247.485 | 4.879 | 1.744 / 44.93 | element 3 |
| 6 | -70.699 | 9.207 | air |  |
| 7 | 59.32 | 8 | 1.62041 / 60.29 | element 4 |
| 8 | 27240.533 | d8 | air |  |
| 9 | 170.088 | 2.5 | 1.7552 / 27.51 | element 5 |
| 10 | 58.331 | 8 | 1.62041 / 60.29 | element 6 |
| 11 | -142.242 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 27.381 | 6.979 | 1.7552 / 27.51 | element 7 |
| 14 | -37.647 | 2.5 | 1.71736 / 29.42 | element 8 |
| 15 | 22.052 | 7.283 | air |  |
| 16 | -26.094 | 2.5 | 1.7552 / 27.51 | element 9 |
| 17 | 103.577 | d17 | air |  |
| 18 | -152.78 | 2.5 | 1.7552 / 27.51 | element 10 |
| 19 | 60.448 | 8 | 1.62041 / 60.29 | element 11 |
| 20 | -34.999 | 0.3 | air |  |
| 21 | 194.513 | 6.253 | 1.6935 / 50.29 | element 12 |
| 22 | -51.377 | 0.3 | air |  |
| 23 | 42.53 | 6.541 | 1.618 / 63.39 | element 13 |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 27 | 1.5168 / 64.2 | prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | Example 1, in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Example 1, in text.md |
| f_3 | focal length | position 3 | 29 | mm | 0.116 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the liquid crystal panels. The patent designs and measures the
  lens in this direction, for a screen at infinity.
- The table prints the F-number for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
