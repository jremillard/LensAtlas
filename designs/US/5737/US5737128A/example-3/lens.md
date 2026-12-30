# Zoom lens, 24 elements, 8 to 160 mm, f/1.7 to 2.7

- lens: US5737128A/example-3
- source: US5737128A
- example: Example 3 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8 to 160
- f_number: 1.7 to 2.7
- half_field_deg: 34.5 to 1.95
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device with inner focusing method".
It has 24 elements with spherical surfaces only. The focal length is 8 to 160 mm at f/1.7 to 2.7,
with a half field of 34.5 to 1.95 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d20 | d23 | d44 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.7 | 34.5 | 0.52 | 58.26 | 6 | 8.250944 |
| 2 | 16 | not given | not given | 22.64 | 32.92 | 9.22 | 8.256971 |
| 3 | 48 | not given | not given | 43.59 | 9.5 | 11.7 | 8.244054 |
| 4 | 96 | not given | not given | 51.03 | 5.75 | 8.01 | 8.240025 |
| 5 | 160 | 2.7 | 1.95 | 54.34 | 9.23 | 1.21 | 8.234928 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.224 | 2.7 | 1.85649 / 32.3 | element 1 |
| 2 | 186.083 | 6.51 | air |  |
| 3 | 455.997 | 12.01 | 1.43985 / 95 | element 2 |
| 4 | -127.284 | 7.88 | air |  |
| 5 | 142.838 | 2.5 | 1.79013 / 44.2 | element 3 |
| 6 | 99.498 | 0.02 | air |  |
| 7 | 98.215 | 15.15 | 1.43985 / 95 | element 4 |
| 8 | -234.945 | 0.2 | air |  |
| 9 | 114.271 | 10.09 | 1.6052 / 65.5 | element 5 |
| 10 | -511.37 | 0.15 | air |  |
| 11 | 59.804 | 6.26 | 1.6052 / 65.5 | element 6 |
| 12 | 114.982 | d12 | air |  |
| 13 | 47.01 | 0.9 | 1.88814 / 40.8 | element 7 |
| 14 | 16.663 | 6.7 | air |  |
| 15 | -56.863 | 0.8 | 1.82017 / 46.6 | element 8 |
| 16 | 33.831 | 4.47 | air |  |
| 17 | 29.158 | 5.32 | 1.826 / 23.7 | element 9 |
| 18 | -52.029 | 0.9 | air |  |
| 19 | -31.823 | 0.8 | 1.75844 / 52.3 | element 10 |
| 20 | 72.877 | d20 | air |  |
| 21 | -29.012 | 0.75 | 1.77621 / 49.6 | element 11 |
| 22 | 70.928 | 1.24 | 1.93301 / 21.3 | element 12 |
| 23 | -370.095 | d23 | air |  |
| 24 | infinity | 1.3 | air | stop |
| 25 | 263.19 | 4.11 | 1.62287 / 60.3 | element 13 |
| 26 | -54.541 | 0.18 | air |  |
| 27 | 156.992 | 3.3 | 1.50014 / 65 | element 14 |
| 28 | -126.947 | 0.15 | air |  |
| 29 | 47.125 | 7.68 | 1.50349 / 56.4 | element 15 |
| 30 | -40.483 | 1.5 | 1.83945 / 42.7 | element 16 |
| 31 | -252.408 | 28 | air |  |
| 32 | 78.868 | 5.51 | 1.48915 / 70.2 | element 17 |
| 33 | -41.808 | 0.3 | air |  |
| 34 | -67.885 | 1.4 | 1.88814 / 40.8 | element 18 |
| 35 | 23.625 | 7.81 | 1.51825 / 64.2 | element 19 |
| 36 | -67.344 | 0.2 | air |  |
| 37 | 51.956 | 5.93 | 1.51314 / 60.5 | element 20 |
| 38 | -33.404 | 1.3 | 1.83945 / 42.7 | element 21 |
| 39 | -888.472 | 0.15 | air |  |
| 40 | 35.701 | 5.19 | 1.51825 / 64.2 | element 22 |
| 41 | -78.383 | 4.5 | air |  |
| 42 | infinity | 30 | 1.60718 / 38 | element 23 |
| 43 | infinity | 16.2 | 1.51825 / 64.2 | element 24 |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | Example 3 in text.md |
| f_4 | focal length | position 4 | 96 | mm | 0.384 | printed | Example 3 in text.md |
| f_5 | focal length | position 5 | 160 | mm | 0.64 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index: the printed refractive indices are those of the e line (546.1 nm), for example 1.51825 for
  BK7. The Abbe numbers are those of the d line.
- The patent prints the F-number and the field only for both ends.
- The patent text prints radius 36 as "67.344 with a quotation mark: a damaged minus sign. With
  -67.344 all five focal lengths follow and the image stays in place to 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
