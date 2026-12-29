# Camera lens, 11 elements, 294 mm, f/4

- lens: US5579160A/table-2
- source: US5579160A
- example: Table 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system capable of correcting image
position". It has 11 elements with spherical surfaces only. The focal length is 294 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.1521 | 9 | 1.5186 / 69.98 | element 1 |
| 2 | 2192.091 | 1.8 | air |  |
| 3 | 100.6163 | 10 | 1.49782 / 82.52 | element 2 |
| 4 | -401.9355 | 5.4 | air |  |
| 5 | -290.6599 | 4 | 1.75692 / 31.62 | element 3 |
| 6 | 385.4505 | 35.6 | air |  |
| 7 | 75.9182 | 1.9 | 1.64 / 60.03 | element 4 |
| 8 | 29.0411 | 10 | 1.49782 / 82.52 | element 5 |
| 9 | 181.9675 | 4.51604 | air |  |
| 10 | -474.9897 | 4.7 | 1.75692 / 31.62 | element 6 |
| 11 | -57.5926 | 2.5 | 1.64 / 60.03 | element 7 |
| 12 | 65.5807 | 2.2 | air |  |
| 13 | -1460.4334 | 2.5 | 1.7481 / 52.3 | element 8 |
| 14 | 76.1382 | 11.67843 | air |  |
| 15 | 180.9306 | 4.5 | 1.4645 / 65.77 | element 9 |
| 16 | -56.3652 | 0.548 | air |  |
| 17 | -45.6832 | 6 | 1.80458 / 25.5 | element 10 |
| 18 | -268.6981 | 4.3 | air |  |
| 19 | 1546.8469 | 4 | 1.7552 / 27.61 | element 11 |
| 20 | -66.6445 | 120.265 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | the lens table of Table 2 |
| bf | paraxial focus from the last surface of the table |  | 120.265 | mm | 0.481 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05579160-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The last thickness is the sum of two printed spaces, 10.8 to a plane surface and 109.465 from
  there.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d9 = 4.51604, 11.92342; d14 = 11.67843, 4.27105.
- Stop: the drawing shows it behind the last lens group, but the patent does not print its
  distance.
- Field: the plots of the patent are labelled up to this height.
