# Zoom lens, 15 elements, 12.742 to 734.584 mm, f/3.9 to 7.44

- lens: US10295807B2/example-4
- source: US10295807B2
- example: Example 4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.742 to 734.584
- f_number: 3.9 to 7.44
- half_field_deg: 20.2 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements with spherical surfaces only. The focal length is 12.742 to 734.584 mm at f/3.9 to 7.44,
with a half field of 20.2 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 12.742 | 3.9 | 20.2 | 15.029 | 199.163 | 2.74 |
| 2 | 80.467 | 3.89 | 3.3 | 105.616 | 89.699 | 21.617 |
| 3 | 734.584 | 7.44 | 0.4 | 140.929 | 3.112 | 72.891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.13137 | 2.504 | 1.48749 / 70.24 | element 1 |
| 2 | 109.11879 | 16.601 | 1.497 / 81.54 | element 2 |
| 3 | -334.71666 | 1.145 | air |  |
| 4 | 121.49144 | 12.13 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 1.394 | air |  |
| 6 | -1084.38808 | 4 | 1.801 / 34.97 | element 4 |
| 7 | 314.34496 | d7 | air |  |
| 8 | 2458.85221 | 1 | 2.00069 / 25.46 | element 5 |
| 9 | 41.40489 | 4.54 | air |  |
| 10 | -50.01329 | 7 | 1.95906 / 17.47 | element 6 |
| 11 | -19.94426 | 1.02 | 1.91082 / 35.25 | element 7 |
| 12 | -377.31537 | d12 | air |  |
| 13 | 82.68537 | 3.339 | 1.618 / 63.33 | element 8 |
| 14 | -116.39447 | 0.1 | air |  |
| 15 | 53.5406 | 1.163 | 1.90366 / 31.31 | element 9 |
| 16 | 27.63487 | 5.02 | 1.618 / 63.33 | element 10 |
| 17 | 772.82848 | d17 | air |  |
| 18 | infinity | 7.492 | air | stop |
| 19 | -76.2206 | 1 | 1.89781 / 38.22 | element 11 |
| 20 | 121.26208 | 1.829 | 1.62155 / 61.3 | element 12 |
| 21 | -521.93034 | 6.406 | air |  |
| 22 | 20.97422 | 3.698 | 1.67616 / 33.12 | element 13 |
| 23 | 33.20618 | 17.397 | air |  |
| 24 | 54.26052 | 0.934 | 1.89226 / 38.77 | element 14 |
| 25 | 11.17162 | 3.896 | 1.5806 / 39.94 | element 15 |
| 26 | -82.11234 | 20 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 28 | infinity | 10.288 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.742 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 80.467 | mm | 0.322 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 734.584 | mm | 2.94 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
