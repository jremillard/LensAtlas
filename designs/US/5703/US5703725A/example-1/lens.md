# TV camera zoom lens, 21 elements, 8.75 to 126.9 mm, f/1.7

- lens: US5703725A/example-1
- source: US5703725A
- example: Working example 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 126.9
- f_number: 1.72 to 1.93
- half_field_deg: 32.6 to 2.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact high-performance zoom lens". It has 21
elements with spherical surfaces only. The focal length is 8.75 to 126.9 mm at f/1.72 to 1.93, with
a half field of 32.6 to 2.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | 32.6 | 0.5906 | 56.46 | 1.5067 | 2.7128 |
| 2 | 40 | 1.72 | 7.95 | 38.9711 | 12.2117 | 7.3745 | 2.7128 |
| 3 | 126.9 | 1.93 | 2.55 | 51.9753 | 3.1593 | 3.4227 | 2.7128 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1710.2 | 2.8 | 1.7552 / 27.61 | element 1 |
| 2 | 112.7796 | 5.7653 | air |  |
| 3 | 205.6837 | 11.75 | 1.43875 / 94.97 | element 2 |
| 4 | -158.5765 | 7.3006 | air |  |
| 5 | 91.5508 | 12.4 | 1.49782 / 82.52 | element 3 |
| 6 | -375.557 | 0.1 | air |  |
| 7 | 57.9808 | 8 | 1.5924 / 68.33 | element 4 |
| 8 | 154.7114 | d8 | air |  |
| 9 | 142.0576 | 0.9 | 1.840421 / 43.35 | element 5 |
| 10 | 17.5913 | 5.8 | air |  |
| 11 | -50.9553 | 0.9 | 1.840421 / 43.35 | element 6 |
| 12 | 26.6049 | 0.1 | air |  |
| 13 | 22.2776 | 6.7 | 1.6727 / 32.17 | element 7 |
| 14 | -22.1115 | 0.65 | air |  |
| 15 | -19.2022 | 1 | 1.86994 / 39.82 | element 8 |
| 16 | 29 | 3.4 | 1.860741 / 23.01 | element 9 |
| 17 | -114.2127 | d17 | air |  |
| 18 | -29.2573 | 1 | 1.840421 / 43.35 | element 10 |
| 19 | 46.8024 | 3.4 | 1.860741 / 23.01 | element 11 |
| 20 | -219.7862 | d20 | air |  |
| 21 | infinity | 4.6 | air | stop |
| 22 | -68.7288 | 3.9 | 1.51823 / 58.9 | element 12 |
| 23 | -31.2427 | 0.2 | air |  |
| 24 | 67.1786 | 6 | 1.49782 / 82.52 | element 13 |
| 25 | -87.592 | 0.2 | air |  |
| 26 | 69.291 | 5.4 | 1.4645 / 65.77 | element 14 |
| 27 | -129.2852 | 3.8 | air |  |
| 28 | -51.2578 | 2 | 1.79504 / 28.39 | element 15 |
| 29 | -84.8131 | 33.8849 | air |  |
| 30 | 61.5864 | 5.8 | 1.4645 / 65.77 | element 16 |
| 31 | -53.8209 | 0.8 | air |  |
| 32 | -68.6635 | 1.7 | 1.86994 / 39.82 | element 17 |
| 33 | 47.2488 | 7.4 | 1.4645 / 65.77 | element 18 |
| 34 | -41.2692 | 0.2 | air |  |
| 35 | 119.7097 | 6.3 | 1.50137 / 56.41 | element 19 |
| 36 | -30.4299 | 1.7 | 1.86994 / 39.82 | element 20 |
| 37 | -150.1397 | 0.2 | air |  |
| 38 | 38.1423 | 4.6 | 1.4645 / 65.77 | element 21 |
| 39 | -337.1248 | 10 | air |  |
| 40 | infinity | 33.5 | 1.5592 / 53.87 | color separating prism and filters |
| 41 | infinity | 12.7 | 1.5168 / 64.1 | color separating prism and filters |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | Working example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.7128 | mm | 0.02 | printed | Working example 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Working example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.7128 | mm | 0.02 | printed | Working example 1 in text.md |
| f_3 | focal length | position 3 | 126.9 | mm | 0.508 | printed | Working example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.7128 | mm | 0.02 | printed | Working example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass block at the end stands for the prism that splits the colors.
- The thickness of surface 6 is printed as .01000. Used here: 0.1000, as in the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
