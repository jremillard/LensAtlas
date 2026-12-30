# Fisheye projection lens with an image inside, 25 elements, 1.399 mm, f/2.9015

- lens: US10816780B2/example-9
- source: US10816780B2
- example: Example 9, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.399
- f_number: 2.9015
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 25 elements with spherical
surfaces only. The focal length is 1.399 mm at f/2.9015, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 42.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6101 | 1 | 2.001 / 29.1 |  |
| 2 | 4.4591 | 1.1047 | air |  |
| 3 | 4.4476 | 0.5002 | 2.001 / 29.1 |  |
| 4 | 2.0112 | 1.2431 | air |  |
| 5 | -182.1584 | 1.6788 | 1.76458 / 50.3 |  |
| 6 | -2.565 | 0.508 | 1.826 / 25.3 |  |
| 7 | -19.2176 | 0.2551 | air |  |
| 8 | -14.0894 | 2.0908 | 1.497 / 81.6 |  |
| 9 | -3.6153 | 0.1904 | air |  |
| 10 | -34.8246 | 1.758 | 1.497 / 81.6 |  |
| 11 | -6.766 | 0.2053 | air |  |
| 12 | -57.5034 | 1.9012 | 1.71401 / 55.3 |  |
| 13 | -7.9415 | 0.8743 | air |  |
| 14 | -5.7897 | 0.7698 | 1.8283 / 29.9 |  |
| 15 | -9.1528 | 0.3257 | air |  |
| 16 | 28.695 | 1.6836 | 1.8042 / 46.5 |  |
| 17 | -42.3077 | 0.2515 | air |  |
| 18 | 8.5957 | 2.7177 | 1.8467 / 23.8 |  |
| 19 | 431.8166 | 0.653 | air |  |
| 20 | -30.0774 | 6.9947 | 1.77093 / 31.8 |  |
| 21 | 342.8664 | 2.0989 | air |  |
| 22 | -5.0713 | 0.8107 | 1.68341 / 56.7 |  |
| 23 | -6.2668 | 0.4099 | air |  |
| 24 | -6.794 | 0.861 | 1.6303 / 59.7 |  |
| 25 | 12.5251 | 3.5541 | air |  |
| 26 | -14.3666 | 1.9827 | 1.80621 / 29.4 |  |
| 27 | -7.6513 | 0.5926 | air |  |
| 28 | 35.4224 | 3 | 1.80044 / 46.8 |  |
| 29 | -12.6439 | 0.8013 | air |  |
| 30 | 9.397 | 1.6192 | 1.78465 / 48.2 |  |
| 31 | 20.7392 | 1.6407 | air |  |
| 32 | -7.9646 | 1.2727 | 1.80858 / 34.3 |  |
| 33 | 4.2241 | 1.7977 | 1.49697 / 69.3 |  |
| 34 | 36.0248 | 0.9399 | air |  |
| 35 | 12.7467 | 1.4722 | 1.83456 / 24.6 |  |
| 36 | -7.8348 | 0.15 | air |  |
| 37 | 37.1039 | 0.5012 | 1.60758 / 36.7 |  |
| 38 | 4.5971 | 0.3414 | air |  |
| 39 | 6.4723 | 1.5081 | 1.72319 / 54.9 |  |
| 40 | -3.48 | 0.5 | 1.73123 / 28.3 |  |
| 41 | 4.7845 | 0.3887 | air |  |
| 42 | infinity | 0.2119 | air | stop |
| 43 | 4.0037 | 2.399 | 1.8467 / 23.8 |  |
| 44 | 2.5369 | 1.9717 | 1.497 / 81.6 |  |
| 45 | -11.0386 | 1.213 | air |  |
| 46 | 4.7957 | 2.0757 | 1.73293 / 54.1 |  |
| 47 | 4.8609 | 1 | air |  |
| 48 | infinity | 0.8 | 1.5168 / 64.2 | plane plate |
| 49 | infinity | 1.17782 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.399 | mm | 0.0056 | printed | Table 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The printed height of the picture on the display is 2.4436 mm.
- The printed distance behind the last surface (BF) is 0.00442. The sum of all spaces is then 1.1734
  short of the printed total length of 63.7980, and the image lies just that much further back. The
  last distance here is 1.17782.
- The table was read by an AI from the text of the patent and traced before it was taken.
