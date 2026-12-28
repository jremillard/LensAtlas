# Wide-angle lens, 6 elements, 1.162 mm, f/6.51

- lens: US8947789B2/example-4
- source: US8947789B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.162
- f_number: 6.51
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 1.162 mm at f/6.51, with a half
field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.715 | 0.4 | 1.882998 / 40.8 | element 1 |
| 2 | 0.716 | 0.3 | air |  |
| 3 | 5.088 | 1.1 | 1.595509 / 39.24 | element 2 |
| 4 | -1.25 | 0.35 | 1.806098 / 40.92 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.035 | air | stop |
| 7 | infinity | 0.97 | 1.620408 / 60.3 | element 4 |
| 8 | -1.384 | 0.1 | air |  |
| 9 | 3.521 | 1.15 | 1.729157 / 54.68 | element 5 |
| 10 | -1.25 | 0.4 | 1.92286 / 18.9 | element 6 |
| 11 | -3.953 | 0.43 | air |  |
| 12 | infinity | 3.5 | 1.559196 / 53.9 |  |
| 13 | infinity | 0.3 | 1.516329 / 64.1 |  |
| 14 | infinity | -0.000089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.162 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.744 | mm | 0.011 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 65.0 deg | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, radii, distance to the image, object distance.
- Designed for an object 10 mm from the first lens; the printed back focus is the paraxial one for
  infinity. The stop aperture diameter is 0.4 mm.
