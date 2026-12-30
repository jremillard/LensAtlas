# Zoom lens, 22 elements, 8.002 to 128.032 mm, f/1.82 to 2.16

- lens: US6490096B2/example-2
- source: US6490096B2
- example: Example 2, tables 2 and 4, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.002 to 128.032
- f_number: 1.82 to 2.16
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Achromatic lens and zoom lens using the
same". It has 22 elements with spherical surfaces only. The focal length is 8.002 to 128.032 mm at
f/1.82 to 2.16. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d10 | d19 | d22 | d43 |
|---|---|---|---|---|---|---|
| 1 | 8.002 | 1.82 | 0.92 | 50.24 | 3.964 | 0.04378682 |
| 2 | 128.032 | 2.16 | 49.541 | 3.943 | 1.64 | 0.04685732 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -215.586 | 2.25 | 1.81264 / 25.4 | element 1 |
| 2 | 127.078 | 3.57 | air |  |
| 3 | 213.994 | 9.43 | 1.43496 / 95.2 | element 2 |
| 4 | -145.576 | 0.12 | air |  |
| 5 | 173.914 | 7.23 | 1.43496 / 95.2 | element 3 |
| 6 | -318.759 | 7.87 | air |  |
| 7 | 93.933 | 9.21 | 1.62032 / 63.4 | element 4 |
| 8 | -462.817 | 0.12 | air |  |
| 9 | 64.732 | 4.81 | 1.88814 / 40.8 | element 5 |
| 10 | 115.846 | d10 | air |  |
| 11 | 106.468 | 0.85 | 1.88814 / 40.8 | element 6 |
| 12 | 13.262 | 3.874 | air |  |
| 13 | 62.563 | 0.8 | 1.88814 / 40.8 | element 7 |
| 14 | 29.323 | 3.097 | air |  |
| 15 | -41.139 | 2.28 | 1.81643 / 22.8 | element 8 |
| 16 | -21.09 | 1 | 1.82016 / 48.5 | element 9 |
| 17 | 247.926 | 0.12 | air |  |
| 18 | 33.702 | 2.73 | 1.85501 / 23.9 | element 10 |
| 19 | infinity | d19 | air |  |
| 20 | -28.173 | 0.8 | 1.8081 / 46.6 | element 11 |
| 21 | 36.233 | 2.84 | 1.85501 / 23.9 | element 12 |
| 22 | -351.466 | d22 | air |  |
| 23 | infinity | 1.82 | air | stop |
| 24 | infinity | 5.02 | 1.58565 / 46.5 | element 13 |
| 25 | -29.692 | 0.15 | air |  |
| 26 | 159.31 | 3.39 | 1.59143 / 61.2 | element 14 |
| 27 | -2167.1 | 0.12 | air |  |
| 28 | 114.237 | 6.95 | 1.51872 / 64.2 | element 15 |
| 29 | -25.841 | 1.25 | 1.83931 / 37.2 | element 16 |
| 30 | -68.431 | 34.9 | air |  |
| 31 | 46.985 | 6.39 | 1.51872 / 64.2 | element 17 |
| 32 | -39.828 | 0.12 | air |  |
| 33 | -1128.211 | 4.84 | 1.48914 / 70.4 | element 18 |
| 34 | -26.754 | 1.3 | 1.83945 / 42.7 | element 19 |
| 35 | 27.903 | 1.25 | air |  |
| 36 | 33.776 | 8.71 | 1.48914 / 70.4 | element 20 |
| 37 | -17.787 | 1.25 | 1.83945 / 42.7 | element 21 |
| 38 | -39.983 | 0.12 | air |  |
| 39 | 85.513 | 5.42 | 1.52033 / 59 | element 22 |
| 40 | -30.988 | 10.331 | air |  |
| 41 | infinity | 33 | 1.6117 / 46.4 | block of the colour prism |
| 42 | infinity | 13.2 | 1.51825 / 64.1 | block of the colour prism |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.002 | mm | 0.032 | printed | Example 2, tables 2 and 4, in text.md |
| f_2 | focal length | position 2 | 128.032 | mm | 0.512 | printed | Example 2, tables 2 and 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the table prints the focal lengths 8.002 to 428.032. The long one is
  128.032: the table prints a zoom ratio of 16, and the traced lens gives it.
- The table was read by an AI from the text of the patent and traced before it was taken.
