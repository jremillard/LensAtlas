# Zoom lens, 20 elements, 10.4 to 99.8 mm, f/1.7

- lens: US5191475A/example-3
- source: US5191475A
- example: Example 3 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.4 to 99.8
- f_number: 1.7
- half_field_deg: 27.85
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 10.4 to 99.8 mm at f/1.7, with a half field of 27.85 degrees. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not name the wavelength of the indices. They are values of the e line (546.1 nm)
  of known glasses (for example 1.81265 / 25.4). The Abbe numbers are those of the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 10.4 | 1.7 | 27.85 | 1.49 | 62.69 | 2.15 | 3.9803 |
| 2 | 99.8 | 1.7 | not given | 58.21 | 6.69 | 1.43 | 3.9841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -696.661 | 5.29 | 1.81265 / 25.4 | element 1 |
| 2 | 172.951 | 15.58 | 1.60548 / 60.7 | element 2 |
| 3 | -193.102 | 0.23 | air |  |
| 4 | 154.848 | 8.76 | 1.60548 / 60.7 | element 3 |
| 5 | infinity | 0.23 | air |  |
| 6 | 66.583 | 9.89 | 1.60548 / 60.7 | element 4 |
| 7 | 141.636 | d7 | air |  |
| 8 | 87.651 | 2.02 | 1.71615 / 53.8 | element 5 |
| 9 | 22.618 | 8.99 | air |  |
| 10 | -34.228 | 2.02 | 1.71615 / 53.8 | element 6 |
| 11 | 25.905 | 7.01 | 1.81265 / 25.4 | element 7 |
| 12 | 283.385 | d12 | air |  |
| 13 | -33.968 | 1.55 | 1.76651 / 40.1 | element 8 |
| 14 | 43.779 | 3.83 | 1.81265 / 25.4 | element 9 |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 2 | air |  |
| 17 | -203.987 | 4.74 | 1.64419 / 34.5 | element 10 |
| 18 | -35.909 | 0.16 | air |  |
| 19 | 104.123 | 8.71 | 1.57124 / 56.3 | element 11 |
| 20 | -17.794 | 1.5 | 1.62984 / 39.2 | element 12 |
| 21 | -124.948 | 38 | air |  |
| 22 | -48.696 | 5.11 | 1.63004 / 35.7 | element 13 |
| 23 | -26.81 | 0.15 | air |  |
| 24 | -43.311 | 1.5 | 1.83932 / 37.2 | element 14 |
| 25 | 27.644 | 9.54 | 1.50014 / 65 | element 15 |
| 26 | -37.619 | 0.15 | air |  |
| 27 | 35.596 | 7.05 | 1.60718 / 38 | element 16 |
| 28 | -128.115 | 0.15 | air |  |
| 29 | 49.259 | 4.83 | 1.5344 / 48.9 | element 17 |
| 30 | -677.709 | 1.5 | 1.83932 / 37.2 | element 18 |
| 31 | 24.553 | 2 | air |  |
| 32 | 24.835 | 6.16 | 1.6226 / 60.3 | element 19 |
| 33 | -938.344 | 5 | air |  |
| 34 | infinity | 50 | 1.51825 / 64.1 | element 20 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.4 | mm | 0.0416 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 99.8 | mm | 0.399 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
