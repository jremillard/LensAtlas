# Fisheye projection lens with an image inside, 18 elements, 0.8914 mm, f/2.0811

- lens: US10816780B2/example-11
- source: US10816780B2
- example: Example 11, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8914
- f_number: 2.0811
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens with an image inside by Panasonic from the patent "Lens system, and image
projection apparatus and imaging apparatus that include the same". It has 18 elements with spherical
surfaces only. The focal length is 0.8914 mm at f/2.0811, with a half field of 95 degrees.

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
| 1 | 6.428 | 0.7 | 2.001 / 29.1 |  |
| 2 | 3.3364 | 1.0639 | air |  |
| 3 | 4.4432 | 0.5 | 2.001 / 29.1 |  |
| 4 | 1.7913 | 1.1016 | air |  |
| 5 | 32.2228 | 1.4 | 1.8042 / 46.5 |  |
| 6 | -1.1678 | 1.5 | 1.74446 / 27.1 |  |
| 7 | -31.3933 | 0.5085 | air |  |
| 8 | -5.328 | 1.6036 | 1.8042 / 46.5 |  |
| 9 | -3.1942 | 0.15 | air |  |
| 10 | -59.4974 | 1.6382 | 1.8042 / 46.5 |  |
| 11 | -5.7631 | 0.903 | air |  |
| 12 | -3.7649 | 0.5 | 1.62004 / 35.4 |  |
| 13 | -5.2614 | 1.3658 | air |  |
| 14 | 24.599 | 1.5 | 1.8467 / 23.8 |  |
| 15 | -21.0082 | 23.6491 | air |  |
| 16 | 57.6409 | 1.5 | 1.8117 / 39.5 |  |
| 17 | -21.7313 | 4.0719 | air |  |
| 18 | -6.1725 | 1 | 1.72915 / 54.7 |  |
| 19 | 26.4806 | 2.5 | 1.71826 / 29.0 |  |
| 20 | -8.8984 | 2.8756 | air |  |
| 21 | 6.4599 | 1.7569 | 1.80391 / 46.5 |  |
| 22 | 86.9407 | 2.766 | air |  |
| 23 | -20.9957 | 0.5 | 1.76551 / 26.3 |  |
| 24 | 4.0268 | 0.4569 | air |  |
| 25 | 21.7354 | 1.4071 | 1.72914 / 54.7 |  |
| 26 | -2.5321 | 0.5 | 1.80927 / 24.8 |  |
| 27 | -21.0342 | 0.15 | air |  |
| 28 | infinity | 0.15 | air | stop |
| 29 | 4.9632 | 0.5 | 1.81082 / 40.2 |  |
| 30 | 3.6716 | 1.4506 | 1.487 / 70.4 |  |
| 31 | -9.4202 | 0.9743 | air |  |
| 32 | 9.8612 | 2 | 1.68517 / 56.6 |  |
| 33 | 17.3112 | 1 | air |  |
| 34 | infinity | 3.6 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | 0.4495 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8914 | mm | 0.00357 | printed | Table 31 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. The patent
  prints focal length and F-number with a minus sign. The signs are dropped here.
- The printed height of the picture on the display is 1.4791 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
