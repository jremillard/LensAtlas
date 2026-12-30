# Zoom lens, 16 elements, 32.509 to 44.005 mm, f/2.5 to 2.33

- lens: US6785055B2/example-12
- source: US6785055B2
- example: Example 12 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.509 to 44.005
- f_number: 2.5 to 2.33
- half_field_deg: 16.8 to 22.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 32.509 to 44.005 mm at f/2.5 to 2.33, with a half field
of 16.8 to 22.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d18 | d22 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 44.005 | 2.5 | 16.8 | 4.4 | 1 | 25.8 | 9.85 | 19.7 | 0.597 |
| 2 | 38.306 | 2.4 | 19.15 | 5.802 | 6.215 | 19.182 | 19.35 | 10.2 | 0.594 |
| 3 | 32.509 | 2.33 | 22.25 | 8.265 | 12.04 | 10.896 | 27.65 | 1.9 | 0.589 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.028 | 2.6 | 1.5168 | element 1 |
| 2 | 37.837 | 7 | air |  |
| 3 | 644.841 | 5.8 | 1.713 | element 2 |
| 4 | -61.528 | 0.218 | air |  |
| 5 | 111.915 | 2 | 1.62041 | element 3 |
| 6 | 33.953 | 12.5 | air |  |
| 7 | -24.243 | 1.8 | 1.5168 | element 4 |
| 8 | -77.516 | d8 | air |  |
| 9 | -56.566 | 1.9 | 1.71736 | element 5 |
| 10 | 142.293 | 9.2 | 1.7725 | element 6 |
| 11 | -36.032 | d11 | air |  |
| 12 | 50.807 | 7.5 | 1.4931 | element 7 |
| 13 | -126.893 | d13 | air |  |
| 14 | -56.864 | 1.5 | 1.48749 | element 8 |
| 15 | 32.311 | 2 | air |  |
| 16 | 38.04 | 3.5 | 1.7552 | element 9 |
| 17 | 122.104 | 0.65 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 213.814 | 1.6 | 1.834 | element 10 |
| 20 | 84.16 | 1 | air |  |
| 21 | 63.286 | 4.8 | 1.4931 | element 11 |
| 22 | -170.997 | d22 | air |  |
| 23 | 129.915 | 7 | 1.4931 | element 12 |
| 24 | -44.651 | 1.7 | air |  |
| 25 | -46.154 | 2 | 1.834 | element 13 |
| 26 | 67.991 | 5.7 | air |  |
| 27 | -186.413 | 3.5 | 1.4931 | element 14 |
| 28 | -65.463 | 0.3 | air |  |
| 29 | 140.187 | 6.8 | 1.4931 | element 15 |
| 30 | -59.074 | 0.2 | air |  |
| 31 | 50.117 | 6.5 | 1.4931 | element 16 |
| 32 | infinity | 26.104 | air |  |
| 33 | infinity | 25 | 1.5168 | filter or cover plate |
| 34 | infinity | 5 | air |  |
| 35 | infinity | 3 | 1.50847 | filter or cover plate |
| 36 | infinity | d36 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.005 | mm | 0.176 | printed | Example 12 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.597 | mm | 0.03 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 38.306 | mm | 0.153 | printed | Example 12 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.594 | mm | 0.03 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 32.509 | mm | 0.13 | printed | Example 12 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.589 | mm | 0.03 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
