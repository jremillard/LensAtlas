# Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5001 to 2.5

- lens: US10816780B2/example-6
- source: US10816780B2
- example: Example 6, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.65
- f_number: 2.5001 to 2.5
- half_field_deg: 102
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 23 elements with spherical
surfaces only. The focal length is 8.65 mm at f/2.5001 to 2.5, with a half field of 102 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d18 | d49 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 8.65 | 2.50006 | 102 | 1.9847 | 6.3331 | 9.2347 | 4000 |
| 2 | 8.6499 | 2.50013 | 102 | 2 | 6.3178 | 9.25308 | 2000 |
| 3 | 8.65 | 2.50003 | 102 | 1.9817 | 6.336 | 9.22675 | 7000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.2836 | 3.5 | 1.8042 / 46.5 |  |
| 2 | 32.8167 | 9.1855 | air |  |
| 3 | 51.6469 | 2.5 | 1.8042 / 46.5 |  |
| 4 | 21.436 | 9.5334 | air |  |
| 5 | 158.8528 | 2 | 1.78637 / 48.1 |  |
| 6 | 19.0012 | 4.514 | air |  |
| 7 | 23.4602 | 14.0416 | 1.56953 / 42.2 |  |
| 8 | -66.6478 | 3.5943 | air |  |
| 9 | -59.8769 | 15 | 1.74062 / 53.1 |  |
| 10 | -12.786 | 0.2 | air |  |
| 11 | -12.8328 | 2 | 1.81546 / 24.6 |  |
| 12 | 174.3731 | 2.1423 | air |  |
| 13 | 2743.2667 | 8.0357 | 1.60555 / 61.1 |  |
| 14 | -24.9234 | d14 | air |  |
| 15 | 79.6291 | 15 | 1.48834 / 70.3 |  |
| 16 | -54.4042 | 17.5119 | air |  |
| 17 | -39.8136 | 3 | 1.65446 / 32.3 |  |
| 18 | 127.5514 | d18 | air |  |
| 19 | -592.7472 | 11.8268 | 1.8467 / 23.8 |  |
| 20 | -54.3227 | 0.2 | air |  |
| 21 | 774.3452 | 8.8933 | 1.8467 / 23.8 |  |
| 22 | -107.4805 | 0.2 | air |  |
| 23 | 49.0836 | 15 | 1.8467 / 23.8 |  |
| 24 | 74.4536 | 36.0634 | air |  |
| 25 | -470.2245 | 8.1388 | 1.60373 / 61.2 |  |
| 26 | -47.7886 | 1.8935 | air |  |
| 27 | -41.8081 | 2 | 1.76178 / 26.4 |  |
| 28 | 50.5997 | 72.3779 | air |  |
| 29 | -1002.2396 | 8.46 | 1.72883 / 54.7 |  |
| 30 | -79.6558 | 98.9392 | air |  |
| 31 | 164.8547 | 4.7111 | 1.84218 / 24.9 |  |
| 32 | -230.018 | 1.2142 | air |  |
| 33 | -140.0696 | 2 | 1.59196 / 60.8 |  |
| 34 | 2040.7234 | 32.7875 | air |  |
| 35 | infinity | 61.8829 | air | stop |
| 36 | 156.1488 | 2 | 1.8055 / 29.4 |  |
| 37 | 64.0878 | 4.2535 | air |  |
| 38 | 146.262 | 8.84 | 1.55032 / 75.5 |  |
| 39 | -48.3282 | 0.6276 | air |  |
| 40 | -51.4569 | 2 | 1.80458 / 27.5 |  |
| 41 | 220.0491 | 0.2 | air |  |
| 42 | 105.3654 | 10.9274 | 1.55032 / 75.5 |  |
| 43 | -50.5269 | 0.905 | air |  |
| 44 | -47.7352 | 2.5 | 1.80519 / 28.9 |  |
| 45 | -76.0549 | 0.2 | air |  |
| 46 | 94.9422 | 6.6812 | 1.72968 / 54.6 |  |
| 47 | -371.3053 | 10 | air |  |
| 48 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | d49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.65 | mm | 0.0346 | printed | Table 16 |
| f_2 | focal length | position 2 | 8.6499 | mm | 0.0346 | printed | Table 16 |
| f_3 | focal length | position 3 | 8.65 | mm | 0.0346 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The picture is thrown on a dome. The screen is a sphere with the radius 5200, 2600 or 9100 mm for
  the three distances. The distance is counted along the axis.
- The printed height of the picture on the display is 15.3432 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
