# Zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04

- lens: US7268955B2/example-2
- source: US7268955B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.5 to 98.5
- f_number: 2.04
- half_field_deg: 17.18 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imager using the same". It has
21 elements with spherical surfaces only. The focal length is 35.5 to 98.5 mm at f/2.04, with a half
field of 17.18 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d25 | d32 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.5 | 2.04 | 17.185 | 1 | 38.53468 | 1.66216 | 10.77598 | 40.09922 |
| 2 | 59.2 | 2.04 | 10.35 | 15.7081 | 17.12815 | 4.93999 | 7.49814 | 46.79775 |
| 3 | 98.5 | 2.04 | 6.225 | 30.79632 | 1.5 | 10.90659 | 1.53155 | 47.33782 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.4647 | 4.5 | 1.51633 / 64.14 | element 1 |
| 2 | 70.3462 | 7.6347 | air |  |
| 3 | 254.8872 | 8.7564 | 1.51633 / 64.14 | element 2 |
| 4 | -342.4924 | 14.14114 | air |  |
| 5 | 101.4896 | 7.3363 | 1.6779 / 55.34 | element 3 |
| 6 | -793.0165 | 4 | 1.76182 / 26.52 | element 4 |
| 7 | 144.5062 | 2.64224 | air |  |
| 8 | 71.2808 | 9.75 | 1.497 / 81.54 | element 5 |
| 9 | -216.8724 | d9 | air |  |
| 10 | 261.8076 | 2.2227 | 1.67003 / 47.23 | element 6 |
| 11 | 34.5641 | 6.2959 | air |  |
| 12 | -114.5206 | 2.2 | 1.51742 / 52.43 | element 7 |
| 13 | 46.1393 | 7.2039 | 1.78472 / 25.68 | element 8 |
| 14 | -76.8615 | 2.2776 | air |  |
| 15 | -134.6644 | 2.2454 | 1.7495 / 35.28 | element 9 |
| 16 | 146.9013 | 4.6689 | air |  |
| 17 | -34.2611 | 3.376 | 1.48749 / 70.23 | element 10 |
| 18 | -252.7804 | d18 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 91.3676 | 4.6212 | 1.72916 / 54.68 | element 11 |
| 21 | -196.8329 | 0.112 | air |  |
| 22 | 48.7795 | 10.3931 | 1.497 / 81.54 | element 12 |
| 23 | -54.0172 | 1.518 | air |  |
| 24 | -50.4396 | 2.5 | 1.68893 / 31.07 | element 13 |
| 25 | -174.4774 | d25 | air |  |
| 26 | -128.4933 | 2.5084 | 1.62004 / 36.26 | element 14 |
| 27 | 65.4196 | 6.9346 | air |  |
| 28 | -27.2588 | 2.5 | 1.62004 / 36.26 | element 15 |
| 29 | -276.0557 | 4.8512 | 1.80518 / 25.42 | element 16 |
| 30 | -47.6494 | 0.1021 | air |  |
| 31 | -151.3743 | 5.0693 | 1.497 / 81.54 | element 17 |
| 32 | -43.0894 | d32 | air |  |
| 33 | 261.1296 | 6.7533 | 1.497 / 81.54 | element 18 |
| 34 | -48.8666 | 0.2 | air |  |
| 35 | 84.3111 | 4.9058 | 1.48749 / 70.23 | element 19 |
| 36 | -173.3058 | 2.4696 | air |  |
| 37 | -50.3376 | 2.5672 | 1.801 / 34.97 | element 20 |
| 38 | 182.7879 | 0.2 | air |  |
| 39 | 59.7671 | 9.1154 | 1.72916 / 54.68 | element 21 |
| 40 | infinity | d40 | air |  |
| 41 | infinity | 4.5 | 1.51633 / 64.14 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.5 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 59.2 | mm | 0.237 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 98.5 | mm | 0.394 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
