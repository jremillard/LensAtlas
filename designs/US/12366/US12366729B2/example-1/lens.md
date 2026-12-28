# Telephoto lens, 19 elements, 392.005 mm, f/2.9

- lens: US12366729B2/example-1
- source: US12366729B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.005
- f_number: 2.9
- half_field_deg: 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 19 elements with spherical surfaces only. The focal length
is 392.005 mm at f/2.9, with a half field of 3.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.13375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 7 | 1.5186 / 69.89 | element 1 |
| 2 | 50155.639 | 0.3 | air |  |
| 3 | 172.1985 | 12 | 1.433852 / 95.25 | element 2 |
| 4 | 559.2575 | 119.077 | air |  |
| 5 | 141.8474 | 11.5 | 1.433852 / 95.25 | element 3 |
| 6 | -457.997 | 2.1814 | air |  |
| 7 | -638.2538 | 3 | 1.68376 / 37.64 | element 4 |
| 8 | 269.5417 | 21.6254 | air |  |
| 9 | 103.5879 | 8 | 1.66382 / 27.35 | element 5 |
| 10 | -5000 | 1.5 | air |  |
| 11 | -571.5429 | 3 | 1.738 / 32.26 | element 6 |
| 12 | 65.7381 | 7 | 1.49782 / 82.57 | element 7 |
| 13 | 240.393 | 19.5899 | air |  |
| 14 | 76.6984 | 7.25 | 1.59349 / 66.99 | element 8 |
| 15 | 479.2851 | 5.8959 | air |  |
| 16 | 357.8302 | 4 | 1.95375 / 32.33 | element 9 |
| 17 | 45.0894 | 7.5433 | air |  |
| 18 | infinity | 4.3913 | air | stop |
| 19 | -147.6061 | 5.2382 | 1.902 / 25.26 | element 10 |
| 20 | -41.5553 | 1.7 | 1.7432 / 49.26 | element 11 |
| 21 | 336.5036 | 2 | air |  |
| 22 | 152.7003 | 3.388 | 1.755 / 52.34 | element 12 |
| 23 | -1098.657 | 0.3 | air |  |
| 24 | 146.5231 | 5.5 | 1.64 / 60.2 | element 13 |
| 25 | -105.8853 | 1.5 | 1.84666 / 23.8 | element 14 |
| 26 | -264.8737 | 2 | air |  |
| 27 | -269.8582 | 1.7 | 1.64 / 60.2 | element 15 |
| 28 | 199.0203 | 43.8825 | air |  |
| 29 | infinity | 1.5 | 1.5168 / 64.14 |  |
| 30 | infinity | 4 | air |  |
| 31 | 140.9036 | 11.8663 | 1.78472 / 25.64 | element 16 |
| 32 | -46.3311 | 1.7 | 1.94595 / 17.98 | element 17 |
| 33 | -101.645 | 1.2 | air |  |
| 34 | -391.2744 | 4.193 | 1.79504 / 28.69 | element 18 |
| 35 | -97.7638 | 15.2778 | air |  |
| 36 | -71.8729 | 1.7 | 2.001 / 29.12 | element 19 |
| 37 | 600 | 54.5016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.0052 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54.5016 | mm | 0.218 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.13375 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
