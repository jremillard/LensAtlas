# Projection zoom lens, 21 elements, 28.569 to 36.842 mm, f/2.5 to 2.633

- lens: US11181722B2/example-3
- source: US11181722B2
- example: Example 3, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.569 to 36.842
- f_number: 2.5 to 2.633
- half_field_deg: 38.437 to 31.62
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 21 elements with spherical surfaces only. The focal length is 28.569 to 36.842 mm at f/2.5 to
2.633, with a half field of 38.437 to 31.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d18 | d23 | d30 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.569 | 2.5 | 38.437 | 11.632 | 55.095 | 4.982 | 65.535 | 2.215 |
| 2 | 32.401 | 2.562 | 34.961 | 13.27 | 44.271 | 14.14 | 52.486 | 15.292 |
| 3 | 36.842 | 2.633 | 31.62 | 11.074 | 36.236 | 23.903 | 39.602 | 28.643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.813 | 8.8 | 1.72342 / 37.95 |  |
| 2 | 89.173 | 24.543 | air |  |
| 3 | 184.515 | 7.4 | 1.72342 / 37.95 |  |
| 4 | 101.258 | 17.53 | air |  |
| 5 | 149.056 | 18.327 | 1.834 / 37.16 |  |
| 6 | -3904.704 | 0.3 | air |  |
| 7 | 155.263 | 5.4 | 1.7859 / 44.20 |  |
| 8 | 73.049 | 23.823 | air |  |
| 9 | 447.641 | 7 | 1.54072 / 47.23 |  |
| 10 | -1270.282 | 0.3 | air |  |
| 11 | 202.461 | 4.6 | 1.7552 / 27.53 |  |
| 12 | 61.437 | 39.467 | air |  |
| 13 | 127.054 | 17.201 | 1.51633 / 64.14 |  |
| 14 | -83.052 | 0.3 | air |  |
| 15 | -434.636 | 3.8 | 1.497 / 81.61 |  |
| 16 | 75.639 | d16 | air |  |
| 17 | -169.902 | 3.2 | 1.497 / 81.61 |  |
| 18 | 146.525 | d18 | air |  |
| 19 | infinity | 15 | air |  |
| 20 | 317.141 | 7 | 1.51633 / 64.14 |  |
| 21 | -129.261 | 0.3 | air |  |
| 22 | 102.604 | 5.5 | 1.8061 / 40.93 |  |
| 23 | 442.917 | d23 | air |  |
| 24 | -170.039 | 3.2 | 1.437 / 95.10 |  |
| 25 | 80.443 | 16.109 | air |  |
| 26 | -114.916 | 3.2 | 1.437 / 95.10 |  |
| 27 | 111.289 | 5.261 | air |  |
| 28 | 111.85 | 8 | 1.53172 / 48.84 |  |
| 29 | -112.121 | 10 | air |  |
| 30 | infinity | d30 | air | stop |
| 31 | 106.816 | 9.822 | 1.497 / 81.61 |  |
| 32 | -104.548 | 6.586 | air |  |
| 33 | -82.53 | 2.8 | 1.883 / 40.80 |  |
| 34 | 117.091 | 15 | air |  |
| 35 | 184.891 | 9.124 | 1.497 / 81.61 |  |
| 36 | -129.222 | 0.3 | air |  |
| 37 | 174.808 | 11.187 | 1.437 / 95.10 |  |
| 38 | -99.817 | 0.6 | air |  |
| 39 | 259.287 | 3.3 | 1.883 / 40.80 |  |
| 40 | 70.035 | 2.357 | air |  |
| 41 | 75.962 | 9.817 | 1.437 / 95.10 |  |
| 42 | infinity | d42 | air |  |
| 43 | 101.125 | 8.887 | 1.497 / 81.61 |  |
| 44 | -842.499 | 20 | air |  |
| 45 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 46 | infinity | 5 | air |  |
| 47 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 48 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.569 | mm | 0.114 | printed | Table 3 |
| f_2 | focal length | position 2 | 32.401 | mm | 0.13 | printed | Table 3 |
| f_3 | focal length | position 3 | 36.842 | mm | 0.147 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
