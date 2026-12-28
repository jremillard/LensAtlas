# Telephoto lens, 15 elements, 392.18 mm, f/2.9

- lens: US10353185B2/embodiment-1
- source: US10353185B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.18
- f_number: 2.9
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Conversion lens, and imaging optical
system and optical apparatus including conversion lens". It has 15 elements with spherical surfaces
only. The focal length is 392.18 mm at f/2.9, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.465 | 15.81 | 1.48749 / 70.45 | element 1 |
| 2 | -517.524 | 29.13 | air |  |
| 3 | 145.749 | 21.85 | 1.43387 / 95.1 | element 2 |
| 4 | -310.36 | 0.08 | air |  |
| 5 | -309.759 | 4.3 | 1.65412 / 39.68 | element 3 |
| 6 | 260.211 | 26.17 | air |  |
| 7 | 90.793 | 15.28 | 1.43387 / 95.1 | element 4 |
| 8 | 529.656 | 0.25 | air |  |
| 9 | 67.742 | 6 | 1.48749 / 70.23 | element 5 |
| 10 | 52.993 | 29.99 | air |  |
| 11 | 807.025 | 6.6 | 1.8081 / 22.76 | element 6 |
| 12 | -149.923 | 3.2 | 1.834 / 37.16 | element 7 |
| 13 | 132.03 | 81.82 | air |  |
| 14 | infinity | 3.43 | air | stop |
| 15 | 365.029 | 6.38 | 1.6516 / 58.55 | element 8 |
| 16 | -64.603 | 2.18 | 1.84666 / 23.78 | element 9 |
| 17 | -140.611 | 4.43 | air |  |
| 18 | 88.023 | 4.87 | 1.84666 / 23.78 | element 10 |
| 19 | -141.829 | 1.7 | 1.6968 / 55.53 | element 11 |
| 20 | 40.372 | 5.33 | air |  |
| 21 | -141.777 | 1.7 | 1.83481 / 42.71 | element 12 |
| 22 | 95.226 | 3.39 | air |  |
| 23 | 99.547 | 5.56 | 1.804 / 46.57 | element 13 |
| 24 | -250.416 | 10.03 | air |  |
| 25 | 59.528 | 7.72 | 1.74951 / 35.33 | element 14 |
| 26 | -105.426 | 2 | 1.8081 / 22.76 | element 15 |
| 27 | 107.015 | 4.26 | air |  |
| 28 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 29 | infinity | 22.09 | air |  |
| 30 | infinity | 44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.18 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 44 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
