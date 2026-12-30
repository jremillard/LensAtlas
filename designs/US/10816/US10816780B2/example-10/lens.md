# Fisheye projection lens with an image inside, 18 elements, 0.8914 mm, f/2.0804

- lens: US10816780B2/example-10
- source: US10816780B2
- example: Example 10, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8914
- f_number: 2.0804
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 18 elements with spherical
surfaces only. The focal length is 0.8914 mm at f/2.0804, with a half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4247 | 0.7 | 2.001 / 29.1 |  |
| 2 | 3.3347 | 1.0732 | air |  |
| 3 | 4.5107 | 0.5 | 2.001 / 29.1 |  |
| 4 | 1.7846 | 1.0969 | air |  |
| 5 | 30.1047 | 1.4 | 1.8042 / 46.5 |  |
| 6 | -1.1554 | 1.5 | 1.74077 / 27.8 |  |
| 7 | -35.2975 | 0.5097 | air |  |
| 8 | -5.2952 | 1.595 | 1.8042 / 46.5 |  |
| 9 | -3.1742 | 0.15 | air |  |
| 10 | -54.4259 | 1.6307 | 1.8042 / 46.5 |  |
| 11 | -5.682 | 0.8979 | air |  |
| 12 | -3.7221 | 0.5 | 1.64769 / 33.8 |  |
| 13 | -5.0535 | 1.7001 | air |  |
| 14 | 25.9371 | 1.5 | 1.84666 / 23.8 |  |
| 15 | -21.0684 | 23.5277 | air |  |
| 16 | 53.3683 | 1.5 | 1.83481 / 42.7 |  |
| 17 | -22.4517 | 3.9682 | air |  |
| 18 | -6.2507 | 1 | 1.72916 / 54.7 |  |
| 19 | 19.2497 | 2.5 | 1.71736 / 29.5 |  |
| 20 | -9.0854 | 2.753 | air |  |
| 21 | 6.4316 | 1.733 | 1.8042 / 46.5 |  |
| 22 | 80.7531 | 2.7494 | air |  |
| 23 | -23.2046 | 0.5 | 1.76182 / 26.6 |  |
| 24 | 3.9372 | 0.4494 | air |  |
| 25 | 19.0726 | 1.4004 | 1.72916 / 54.7 |  |
| 26 | -2.5084 | 0.5 | 1.80518 / 25.5 |  |
| 27 | -26.1994 | 0.15 | air |  |
| 28 | infinity | 0.15 | air | stop |
| 29 | 4.7979 | 0.5 | 1.91082 / 35.2 |  |
| 30 | 3.6284 | 1.2602 | 1.48749 / 70.4 |  |
| 31 | -9.0801 | 0.9392 | air |  |
| 32 | 9.8118 | 2 | 1.72916 / 54.7 |  |
| 33 | 17.6624 | 1 | air |  |
| 34 | infinity | 3.6 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | 0.45603 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8914 | mm | 0.00357 | printed | Table 28 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The printed height of the picture on the display is 1.4794 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
