# Wide-angle lens, 3 elements, 1 mm, f/4

- lens: US10426323B2/example-3
- source: US10426323B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscopes and
endoscope". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/4, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.2 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.994 | 1.057 | 2.0033 / 28.3 | element 1 |
| 2 | -2.079 | 0 | air |  |
| 3 | infinity | 0.345 | air | stop |
| 4 | 1.963 | 0.345 | 1.95906 / 17.5 | element 2 |
| 5 | 0.852 | 1.355 | 1.90043 / 37.4 | element 3 |
| 6 | -1.914 | 0.575 | air |  |
| 7 | infinity | 1.15 | 1.51633 / 64.1 |  |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.24 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Shown for an object at 9.20 from the first surface, which puts the image on the rear face of the
  optical member; the printed Bf is the back focus for an object at infinity.
