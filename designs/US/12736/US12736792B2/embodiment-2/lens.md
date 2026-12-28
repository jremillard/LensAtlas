# Microscope objective, 9 elements, 21.015 mm, f/2.627

- lens: US12736792B2/embodiment-2
- source: US12736792B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.015
- f_number: 2.627
- half_field_deg: 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 9 elements with spherical surfaces only. The focal length is 21.015 mm at f/2.63, with
a half field of 4.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -6.858 | air | stop in the patent, stop |
| 2 | -16.029 | 1.05 | 1.618 / 63.41 | 1 in the patent, element 1 |
| 3 | 39.132 | 0 | air | 2 in the patent |
| 4 | 39.132 | 3.4 | 2.0007 / 25.43 | 3 in the patent, element 2 |
| 5 | -114.358 | 4.013 | air | 4 in the patent |
| 6 | -31.449 | 14.03 | 1.883 / 40.85 | 5 in the patent, element 3 |
| 7 | -29.649 | 0.099 | air | 6 in the patent |
| 8 | 149.315 | 12.28 | 1.8501 / 30.06 | 7 in the patent, element 4 |
| 9 | 37.631 | 0 | air | 8 in the patent |
| 10 | 37.631 | 5.51 | 1.5928 / 68.34 | 9 in the patent, element 5 |
| 11 | -44.934 | 0.098 | air | 10 in the patent |
| 12 | 24.69 | 6.4 | 1.4378 / 94.52 | 11 in the patent, element 6 |
| 13 | -56.137 | 0 | air | 12 in the patent |
| 14 | -56.137 | 1.05 | 1.8467 / 23.79 | 13 in the patent, element 7 |
| 15 | 25.271 | 0 | air | 14 in the patent |
| 16 | 25.271 | 5.21 | 1.4565 / 90.47 | 15 in the patent, element 8 |
| 17 | -69.875 | 4.544 | air | 16 in the patent |
| 18 | 18.849 | 10.87 | 1.946 / 17.94 | 17 in the patent, element 9 |
| 19 | 23.037 | 16.401 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.015 | mm | 0.0841 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.11 deg | 1.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
