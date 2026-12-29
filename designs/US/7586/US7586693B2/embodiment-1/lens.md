# Telephoto lens, 14 elements, 392 mm, f/2.86

- lens: US7586693B2/embodiment-1
- source: US7586693B2
- example: Embodiment 1, page 7 of the PDF
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.86
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Fujinon Corporation from the patent "Telephoto lens". It has 14 elements with
spherical surfaces only. The focal length is 392 mm at f/2.86, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 23.0326 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.3877 | 16 | 1.497 / 81.6 | element 1 |
| 2 | -421.6575 | 0.5051 | air |  |
| 3 | 185.7245 | 20 | 1.49782 / 82.5 | element 2 |
| 4 | -388.9697 | 1.9992 | air |  |
| 5 | -352.9749 | 6.5 | 1.804 / 46.6 | element 3 |
| 6 | 364.9762 | 131.1822 | air |  |
| 7 | 80.7518 | 4.5 | 1.804 / 46.6 | element 4 |
| 8 | 53.4171 | 19 | 1.497 / 81.6 | element 5 |
| 9 | -520.8937 | 25.2481 | air |  |
| 10 | -333.5433 | 2.7 | 1.804 / 46.6 | element 6 |
| 11 | 66.1588 | 6.6634 | air |  |
| 12 | -128.4998 | 6 | 1.84665 / 23.8 | element 7 |
| 13 | -45.9588 | 3 | 1.48749 / 70.2 | element 8 |
| 14 | 95.7466 | 31.0326 | air |  |
| 15 | 126.1382 | 5.3 | 1.62041 / 60.3 | element 9 |
| 16 | -120.3545 | 3.0101 | air |  |
| 17 | -72.0893 | 1.1 | 1.80518 / 25.4 | element 10 |
| 18 | -302.003 | 4.2508 | air |  |
| 19 | 104.2272 | 4.7 | 1.69679 / 55.5 | element 11 |
| 20 | -174.5058 | 5.025 | air |  |
| 21 | 133.6799 | 1 | 1.804 / 46.6 | element 12 |
| 22 | 35.875 | 9.5 | 1.6398 / 34.5 | element 13 |
| 23 | -106.0068 | 1.2307 | air |  |
| 24 | -130.9244 | 1.5 | 1.78472 / 25.7 | element 14 |
| 25 | 127.2319 | 4.457 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.1 |  |
| 27 | infinity | 74.7298 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 74.7298 | mm | 0.299 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 7 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US07586693-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 20: 5.025 here, 2.025 there.
