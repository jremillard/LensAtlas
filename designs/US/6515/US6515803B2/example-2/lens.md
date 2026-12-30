# Zoom projection lens, 13 elements, 29 to 40 mm, f/1.78 to 1.5

- lens: US6515803B2/example-2
- source: US6515803B2
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 40
- f_number: 1.78 to 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 29 to 40 mm at f/1.78 to 1.5. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 40 | 1.78 | 6.021 | 6.814 | 11.633 | 4.783 | 6.999394 |
| 2 | 35 | not given | 9.871 | 3.023 | 7.259 | 9.098 | 6.999714 |
| 3 | 29 | 1.5 | 16.591 | 0.3 | 0.3 | 12.06 | 6.999799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.364 | 2.5 | 1.62041 / 60.29 | element 1 |
| 2 | 41.832 | 10.607 | air |  |
| 3 | -148.587 | 2.5 | 1.5168 / 64.2 | element 2 |
| 4 | 73.506 | d4 | air |  |
| 5 | -698.134 | 5.245 | 1.744 / 44.93 | element 3 |
| 6 | -78.884 | 18.529 | air |  |
| 7 | 59.455 | 7.165 | 1.62041 / 60.29 | element 4 |
| 8 | -118.368 | d8 | air |  |
| 9 | 112.292 | 2.5 | 1.7552 / 27.51 | element 5 |
| 10 | 33.992 | 5.22 | 1.62041 / 60.29 | element 6 |
| 11 | 875.457 | 2.153 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 25.38 | 4.561 | 1.7552 / 27.51 | element 7 |
| 14 | 101.238 | 2.5 | 1.6172 / 54 | element 8 |
| 15 | 21.661 | 7.303 | air |  |
| 16 | -53.191 | 2.5 | 1.7552 / 27.51 | element 9 |
| 17 | 45.406 | d17 | air |  |
| 18 | -165.703 | 2.5 | 1.7552 / 27.51 | element 10 |
| 19 | 46.375 | 8 | 1.62041 / 60.29 | element 11 |
| 20 | -48.735 | 0.3 | air |  |
| 21 | 106.483 | 6.188 | 1.62041 / 60.29 | element 12 |
| 22 | -70.311 | 0.3 | air |  |
| 23 | 39.003 | 6.177 | 1.62041 / 60.29 | element 13 |
| 24 | 235.777 | 2 | air |  |
| 25 | infinity | 27 | 1.5168 / 64.2 | prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | Example 2, in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Example 2, in text.md |
| f_3 | focal length | position 3 | 29 | mm | 0.116 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the liquid crystal panels. The patent designs and measures the
  lens in this direction, for a screen at infinity.
- The table prints the F-number for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
