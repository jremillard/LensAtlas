# Wide-angle lens, 7 elements, 1 mm, f/5.79

- lens: US12055702B2/example-3
- source: US12055702B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.79
- half_field_deg: 66.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.79, with
a half field of 66.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.6 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3276 | 1.83006 / 44.99 | element 1 |
| 2 | 0.8651 | 0.367 | air |  |
| 3 | 27.0835 | 0.9961 | 1.66701 / 32.36 | element 2 |
| 4 | -1.1915 | 0.8519 | 1.91038 / 36.96 | element 3 |
| 5 | -2.6212 | 0.2987 | air |  |
| 6 | infinity | 0.0459 | air | stop |
| 7 | 26.2128 | 0.9961 | 1.69474 / 48.91 | element 4 |
| 8 | -1.5419 | 0.3932 | 1.41999 / 70 | element 5 |
| 9 | -2.6213 | 0.1311 | air |  |
| 10 | 3.142 | 0.7995 | 1.54471 / 73.12 | element 6 |
| 11 | -1.6383 | 0.3014 | 1.99999 / 18.55 | element 7 |
| 12 | -3.8808 | 0.4047 | air |  |
| 13 | infinity | 2.8506 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
- Object distance 9.6 is the one given with the aberration diagrams; the table spacing to the image
  plane belongs to it. The printed Bf is the back focus for an object at infinity.
