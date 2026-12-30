# Projection zoom lens, 18 elements, 1.363 to 1 mm, f/2.5 to 2.398

- lens: US9285574B2/example-3
- source: US9285574B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.363 to 1
- f_number: 2.5 to 2.398
- half_field_deg: 19.22 to 25.41
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 18 elements with spherical surfaces only. The focal
length is 1.363 to 1 mm at f/2.5 to 2.398, with a half field of 19.22 to 25.41 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d14 | d21 | d33 | d41 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.363 | 2.5 | 19.22 | 0.184 | 0.48 | 0.071 | 0.742 | 0.522 | 0.959 | 0.012 |
| 2 | 1.167 | 2.447 | 22.14 | 0.184 | 0.72 | 0.183 | 0.39 | 0.946 | 0.536 | 0.012 |
| 3 | 1 | 2.398 | 25.41 | 0.184 | 1.045 | 0.177 | 0.071 | 1.363 | 0.119 | 0.012 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.129 | 0.355 | 1.56883 / 56.04 |  |
| 2 | infinity | 0.007 | air |  |
| 3 | 4.296 | 0.123 | 1.65844 / 50.85 |  |
| 4 | 1.543 | 0.448 | air |  |
| 5 | 83.309 | 0.097 | 1.497 / 81.61 |  |
| 6 | 1.908 | 0.609 | air |  |
| 7 | -1.582 | 0.082 | 1.7552 / 27.53 |  |
| 8 | -12.787 | d8 | air |  |
| 9 | -5.349 | 0.244 | 1.51823 / 58.96 |  |
| 10 | -1.585 | d10 | air |  |
| 11 | infinity | 0.19 | 1.62004 / 36.30 |  |
| 12 | -4.543 | d12 | air |  |
| 13 | 2.478 | 0.203 | 1.744 / 44.90 |  |
| 14 | infinity | d14 | air |  |
| 15 | 8.283 | 0.063 | 1.437 / 95.10 |  |
| 16 | 1.474 | 0.265 | air |  |
| 17 | -1.941 | 0.056 | 1.437 / 95.10 |  |
| 18 | 2.935 | 0.764 | air |  |
| 19 | 5.598 | 0.144 | 1.744 / 44.90 |  |
| 20 | -4.645 | 0.708 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | -3.656 | 0.127 | 1.497 / 81.61 |  |
| 23 | -1.456 | 0.142 | air |  |
| 24 | -1.276 | 0.06 | 1.7859 / 43.93 |  |
| 25 | -8.233 | 0.083 | air |  |
| 26 | 19.662 | 0.159 | 1.497 / 81.61 |  |
| 27 | -2.279 | 0.071 | air |  |
| 28 | 6.903 | 0.19 | 1.497 / 81.61 |  |
| 29 | -2.441 | 0.071 | air |  |
| 30 | -42.002 | 0.073 | 1.8061 / 40.73 |  |
| 31 | 2.282 | 0.164 | air |  |
| 32 | 3.388 | 0.153 | 1.497 / 81.61 |  |
| 33 | -11.557 | d33 | air |  |
| 34 | 8.909 | 0.12 | 1.497 / 81.61 |  |
| 35 | -6.836 | 0.147 | air |  |
| 36 | 2.525 | 0.195 | 1.497 / 81.61 |  |
| 37 | infinity | 0.439 | air |  |
| 38 | infinity | 2.767 | 1.5168 / 64.20 | plane plate |
| 39 | infinity | 0.119 | air |  |
| 40 | infinity | 0.071 | 1.48749 / 70.44 | plane plate |
| 41 | infinity | d41 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.363 | mm | 0.0136 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.167 | mm | 0.0117 | printed | Table 3 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- Misprint corrected: the index of the first lens is printed as 1.51680, but its Abbe number 56.04
  belongs to a glass of 1.56883. With 1.56883 the printed focal lengths and the printed power of the
  front group (-0.8049) come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
