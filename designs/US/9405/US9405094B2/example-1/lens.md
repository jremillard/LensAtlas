# Telephoto lens, 18 elements, 776 mm, f/5.61

- lens: US9405094B2/example-1
- source: US9405094B2
- example: Example 1 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 776
- f_number: 5.61
- half_field_deg: 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Photographing lens, optical apparatus and
method for manufacturing the photographing lens". It has 18 elements with spherical surfaces only.
The focal length is 776 mm at f/5.61, with a half field of 1.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1200.3704 | 5 | 1.5168 / 63.88 | element 1 |
| 2 | 1199.7897 | 1 | air |  |
| 3 | 215.4374 | 18.3 | 1.433852 / 95.25 | element 2 |
| 4 | -1324.2666 | 0.1 | air |  |
| 5 | 244.5972 | 18 | 1.433852 / 95.25 | element 3 |
| 6 | -748.5547 | 2.141 | air |  |
| 7 | -718.5285 | 7.9 | 1.713 / 53.96 | element 4 |
| 8 | 565.0626 | 105.348 | air |  |
| 9 | 141.6097 | 6.9 | 1.713 / 53.96 | element 5 |
| 10 | 75.5451 | 16 | 1.49782 / 82.57 | element 6 |
| 11 | 423.0596 | 71 | air |  |
| 12 | 2495.6575 | 3.5 | 1.83481 / 42.73 | element 7 |
| 13 | 119.7469 | 2.748 | air |  |
| 14 | -436.7564 | 5 | 1.80518 / 25.45 | element 8 |
| 15 | -82.4254 | 3.5 | 1.71999 / 50.27 | element 9 |
| 16 | 229.8391 | 24.66 | air |  |
| 17 | infinity | 4 | air | stop |
| 18 | 133.373 | 8 | 1.54814 / 45.51 | element 10 |
| 19 | -107.8682 | 3.5 | 1.902 / 25.27 | element 11 |
| 20 | 26354.143 | 0.705 | air |  |
| 21 | 99.0798 | 6.5 | 1.51742 / 52.2 | element 12 |
| 22 | -420.225 | 65.264 | air |  |
| 23 | infinity | 5 | air |  |
| 24 | 118.6329 | 5.5 | 1.60342 / 38.03 | element 13 |
| 25 | -42.3309 | 2 | 1.59319 / 67.9 | element 14 |
| 26 | 46.106 | 3 | air |  |
| 27 | -147.3336 | 2 | 1.72916 / 54.61 | element 15 |
| 28 | 82.2884 | 4.5 | air |  |
| 29 | 74.376 | 5 | 1.54814 / 45.51 | element 16 |
| 30 | -844.3085 | 0.5 | air |  |
| 31 | 131.382 | 6.5 | 1.60342 / 38.03 | element 17 |
| 32 | -38.7345 | 2 | 1.95 / 29.37 | element 18 |
| 33 | -97.2215 | 14.21 | air |  |
| 34 | infinity | 2 | 1.5168 / 63.88 |  |
| 35 | infinity | 73.791 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 776 | mm | 3.1 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 73.791 | mm | 0.388 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09405094-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The last thickness is the sum of two printed spaces, 31.791 to a diaphragm and 42 from there.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 71, 88.93; d16 = 24.66, 6.73.
