# Fisheye projection lens with an image inside, 22 elements, 9.7 mm, f/2.5001 to 2.5001

- lens: US10816780B2/example-1
- source: US10816780B2
- example: Example 1, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.7
- f_number: 2.5001 to 2.5001
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 22 elements with spherical
surfaces only. The focal length is 9.7 mm at f/2.5001 to 2.5001, with a half field of 90.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 33. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d16 | d47 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | 2.5001 | 90.1 | 5.8933 | 7.1305 | 9.23349 | 4000 |
| 2 | 9.7001 | 2.50015 | 90.1 | 5.8883 | 7.1355 | 9.25653 | 2000 |
| 3 | 9.7 | 2.50007 | 90.1 | 5.895 | 7.1287 | 9.22351 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.6907 | 3.5 | 1.90366 / 31.3 |  |
| 2 | 34.3224 | 13.0219 | air |  |
| 3 | 105.4716 | 2.5 | 1.83481 / 42.7 |  |
| 4 | 23.2307 | 17.9876 | air |  |
| 5 | -195.2896 | 15 | 1.48749 / 70.4 |  |
| 6 | -65.9586 | 14.0983 | air |  |
| 7 | -136.206 | 15 | 1.72916 / 54.7 |  |
| 8 | -17.527 | 0.5838 | air |  |
| 9 | -17.3898 | 2 | 1.80809 / 22.8 |  |
| 10 | 156.9563 | 1.5042 | air |  |
| 11 | 157.8477 | 6.4774 | 1.59349 / 67.0 |  |
| 12 | -34.3561 | d12 | air |  |
| 13 | 138.6027 | 15 | 1.48749 / 70.4 |  |
| 14 | -57.7438 | 28.9917 | air |  |
| 15 | -37.2812 | 5 | 1.54072 / 47.2 |  |
| 16 | 222.0757 | d16 | air |  |
| 17 | -221.8278 | 11.8628 | 1.80809 / 22.8 |  |
| 18 | -54.2707 | 0.2 | air |  |
| 19 | 129.2222 | 10.0405 | 1.80518 / 25.5 |  |
| 20 | -364.4402 | 0.2 | air |  |
| 21 | 50.7681 | 13.5732 | 1.80518 / 25.5 |  |
| 22 | 83.0117 | 37.7397 | air |  |
| 23 | 550.3961 | 15 | 1.48749 / 70.4 |  |
| 24 | -45.2124 | 1.7326 | air |  |
| 25 | -39.0146 | 3.3163 | 1.834 / 37.3 |  |
| 26 | 53.3015 | 71.7587 | air |  |
| 27 | -1075.9659 | 7.9176 | 1.8042 / 46.5 |  |
| 28 | -74.0975 | 0.2 | air |  |
| 29 | 148.2711 | 5.1939 | 1.80809 / 22.8 |  |
| 30 | -279.8658 | 4.6958 | air |  |
| 31 | -118.6414 | 2 | 1.59349 / 67.0 |  |
| 32 | 375.4537 | 54.2875 | air |  |
| 33 | infinity | 45.6136 | air |  |
| 34 | 161.6341 | 2 | 1.80518 / 25.5 |  |
| 35 | 68.065 | 7.6699 | air |  |
| 36 | 268.9441 | 8.1539 | 1.55032 / 75.5 |  |
| 37 | -44.8005 | 0.972 | air |  |
| 38 | -44.9969 | 2.1387 | 1.80518 / 25.5 |  |
| 39 | -277.8582 | 1.6312 | air |  |
| 40 | 109.068 | 10.8875 | 1.55032 / 75.5 |  |
| 41 | -52.4594 | 0.8188 | air |  |
| 42 | -51.0745 | 2.5 | 1.80518 / 25.5 |  |
| 43 | -85.991 | 4.3155 | air |  |
| 44 | 152.0124 | 5.6915 | 1.72916 / 54.7 |  |
| 45 | -243.696 | 10 | air |  |
| 46 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 47 | infinity | d47 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | Table 1 |
| f_2 | focal length | position 2 | 9.7001 | mm | 0.0388 | printed | Table 1 |
| f_3 | focal length | position 3 | 9.7 | mm | 0.0388 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 4050, 2025 or 7100 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 15.3152 mm.
- Stop: not given in the text. Taken here: the light leaves the display parallel to the axis, as in
  most projectors of this kind. A ray that is parallel to the axis there crosses the axis near this
  surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
