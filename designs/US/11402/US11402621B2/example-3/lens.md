# Camera lens, 8 elements, 1 mm, f/5.01

- lens: US11402621B2/example-3
- source: US11402621B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.01
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/5.01, with a half
field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2249 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1799 | air |  |
| 3 | 3.1536 | 0.2788 | 2.001 / 29.13 | element 1 |
| 4 | 1.1244 | 0.2432 | air |  |
| 5 | 7.7077 | 0.2788 | 2.001 / 29.13 | element 2 |
| 6 | 1.4338 | 0.1529 | air |  |
| 7 | infinity | 0.9894 | 2.001 / 29.13 | element 3 |
| 8 | -1.4338 | 0.7466 | 1.56384 / 60.67 | element 4 |
| 9 | -1.8385 | 0.6836 | air |  |
| 10 | infinity | 0.0315 | air | stop |
| 11 | infinity | 1.1693 | 1.88299 / 40.78 | element 5 |
| 12 | 1.6353 | 1.3402 | 1.5186 / 69.89 | element 6 |
| 13 | -1.4338 | 0.0899 | air |  |
| 14 | 3.3866 | 0.8995 | 1.62041 / 60.29 | element 7 |
| 15 | -1.6353 | 0.2878 | 2.00069 / 25.46 | element 8 |
| 16 | -3.6006 | 0.4028 | air |  |
| 17 | infinity | 2.2937 | 1.5592 / 53.92 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 22 in front of the cover glass, the distance stated for the Table 5 data; the image lies on
  the back face of the last plate (printed distance 0.0000).
