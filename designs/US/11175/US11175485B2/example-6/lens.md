# Zoom lens, 18 elements, 72.1 to 292 mm, f/4.59 to 5.87

- lens: US11175485B2/example-6
- source: US11175485B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.59 to 5.87
- half_field_deg: 16.61 to 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 18 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.59 to 5.87, with a half field of 16.61 to
4.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.59 | 16.61 | 2 | 40.383 | 2 | 15.588 | 38.524313 |
| 2 | 99.9 | 4.76 | 11.86 | 23.304 | 30.413 | 3.305 | 14.284 | 41.023689 |
| 3 | 292 | 5.87 | 4.11 | 67.717 | 2 | 2.001 | 15.587 | 60.029929 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.5391 | 5.639 | 1.48749 / 70.31 | element 1 |
| 2 | 663.8041 | 0.2 | air |  |
| 3 | 103.9783 | 1.7 | 1.834 / 37.18 | element 2 |
| 4 | 62.4686 | 8.805 | 1.497 / 81.73 | element 3 |
| 5 | -43979.183 | d5 | air |  |
| 6 | 146.6152 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 35.8241 | 11.693 | air |  |
| 8 | 37.5245 | 4.696 | 1.68893 / 31.16 | element 5 |
| 9 | -254.6834 | 1 | 1.834 / 37.18 | element 6 |
| 10 | 64.6045 | 5.066 | air |  |
| 11 | -60.5874 | 1 | 1.56883 / 56 | element 7 |
| 12 | 39.1203 | 2.952 | 1.7552 / 27.57 | element 8 |
| 13 | 93.1442 | d13 | air |  |
| 14 | 92.3597 | 3.688 | 1.804 / 46.6 | element 9 |
| 15 | -87.7395 | 0.2 | air |  |
| 16 | 36.8528 | 5.291 | 1.497 / 81.73 | element 10 |
| 17 | -63.3187 | 1.2 | 1.95 / 29.37 | element 11 |
| 18 | 264.8384 | 1.289 | air |  |
| 19 | infinity | 19.911 | air | stop |
| 20 | 52.0583 | 1.2 | 1.85026 / 32.35 | element 12 |
| 21 | 20.7485 | 3.983 | 1.5168 / 63.88 | element 13 |
| 22 | 439.3463 | 0.2 | air |  |
| 23 | 64.0215 | 2.788 | 1.62004 / 36.4 | element 14 |
| 24 | -130.2911 | d24 | air |  |
| 25 | -343.5287 | 2.371 | 1.80518 / 25.45 | element 15 |
| 26 | -47.6881 | 1.474 | air |  |
| 27 | -51.9782 | 1 | 1.7725 / 49.62 | element 16 |
| 28 | 29.6298 | d28 | air |  |
| 29 | -21.036 | 1.3 | 1.603 / 65.44 | element 17 |
| 30 | -30.1613 | 0.2 | air |  |
| 31 | 64.8879 | 2.981 | 1.57501 / 41.51 | element 18 |
| 32 | 614.9077 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.61 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 99.9 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.03 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.86 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.02 | mm | 0.24 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.11 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
