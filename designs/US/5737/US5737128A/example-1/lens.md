# Zoom lens, 24 elements, 9 to 117 mm, f/1.7 to 2

- lens: US5737128A/example-1
- source: US5737128A
- example: Example 1 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9 to 117
- f_number: 1.7 to 2
- half_field_deg: 31.45 to 2.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device with inner focusing method".
It has 24 elements with spherical surfaces only. The focal length is 9 to 117 mm at f/1.7 to 2, with
a half field of 31.45 to 2.7 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 1.7 | 31.45 | 0.88 | 47.01 | 5.4 | 8.244675 |
| 2 | 18 | not given | not given | 20.42 | 24.56 | 8.31 | 8.240782 |
| 3 | 36 | not given | not given | 33.62 | 9.78 | 9.88 | 8.248934 |
| 4 | 72 | not given | not given | 42.45 | 3.3 | 7.54 | 8.239283 |
| 5 | 117 | 2 | 2.7 | 46.47 | 4.71 | 2.1 | 8.242299 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -899.355 | 2.5 | 1.76168 / 27.5 | element 1 |
| 2 | 110.946 | 4.24 | air |  |
| 3 | 179.567 | 10.43 | 1.43985 / 95 | element 2 |
| 4 | -162.561 | 6.98 | air |  |
| 5 | 102.046 | 2 | 1.61673 / 43.8 | element 3 |
| 6 | 60.702 | 0.02 | air |  |
| 7 | 60.679 | 16.09 | 1.62032 / 63.4 | element 4 |
| 8 | -228.657 | 0.15 | air |  |
| 9 | 54.929 | 5.77 | 1.73234 / 54.7 | element 5 |
| 10 | 105.402 | d10 | air |  |
| 11 | 53.206 | 0.8 | 1.88815 / 40.8 | element 6 |
| 12 | 21.213 | 4.57 | air |  |
| 13 | -41.416 | 0.8 | 1.82017 / 46.6 | element 7 |
| 14 | 24.709 | 3.23 | air |  |
| 15 | 28.065 | 0.8 | 1.83945 / 42.7 | element 8 |
| 16 | 20.728 | 5 | 1.7626 / 25.1 | element 9 |
| 17 | -45.999 | 0.8 | 1.88814 / 40.8 | element 10 |
| 18 | 103.594 | d18 | air |  |
| 19 | -29.943 | 0.9 | 1.76077 / 47.8 | element 11 |
| 20 | 40.81 | 2.36 | 1.85501 / 23.9 | element 12 |
| 21 | 1201.272 | d21 | air |  |
| 22 | infinity | 1.1 | air | stop |
| 23 | 159.295 | 3.33 | 1.70558 / 41.2 | element 13 |
| 24 | -60.368 | 0.2 | air |  |
| 25 | 119.213 | 2.27 | 1.50349 / 56.4 | element 14 |
| 26 | -1478.014 | 0.2 | air |  |
| 27 | 74.499 | 6.29 | 1.50349 / 56.4 | element 15 |
| 28 | -26.004 | 1.3 | 1.80811 / 46.6 | element 16 |
| 29 | -114.378 | 28 | air |  |
| 30 | 72.105 | 6.11 | 1.48915 / 70.2 | element 17 |
| 31 | -40.249 | 0.2 | air |  |
| 32 | -92.459 | 1.4 | 1.83932 / 37.2 | element 18 |
| 33 | 46.43 | 6.75 | 1.50014 / 65 | element 19 |
| 34 | -49.362 | 0.2 | air |  |
| 35 | 86.161 | 6.49 | 1.48915 / 70.2 | element 20 |
| 36 | -26.372 | 1.4 | 1.83945 / 42.7 | element 21 |
| 37 | -177.791 | 0.2 | air |  |
| 38 | 38.47 | 4.22 | 1.60548 / 60.7 | element 22 |
| 39 | 1675.041 | 4.1 | air |  |
| 40 | infinity | 30 | 1.60718 / 38 | element 23 |
| 41 | infinity | 16.2 | 1.51825 / 64.2 | element 24 |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | Example 1 in text.md |
| f_4 | focal length | position 4 | 72 | mm | 0.288 | printed | Example 1 in text.md |
| f_5 | focal length | position 5 | 117 | mm | 0.468 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 41 is the front face of a second glass block (n24 = 1.51825, 16.2 mm thick). The paragraph
  number "(53)" stands in the middle of its line in the text, so it was read as air at first.
- Index: the printed refractive indices are those of the e line (546.1 nm), for example 1.51825 for
  BK7. The Abbe numbers are those of the d line.
- The patent prints the F-number and the field only for both ends.
- The patent text prints radius 24 as "60.368 with a quotation mark: a damaged minus sign. With
  -60.368 all five focal lengths follow and the image stays in place to 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
