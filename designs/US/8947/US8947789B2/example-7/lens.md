# Wide-angle lens, 6 elements, 1.305 mm, f/6.07

- lens: US8947789B2/example-7
- source: US8947789B2
- example: Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.305
- f_number: 6.07
- half_field_deg: 62.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 1.305 mm at f/6.07, with a half
field of 62.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.385 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.882998 / 40.8 | element 1 |
| 2 | 0.946 | 0.3 | air |  |
| 3 | 1.964 | 1.1 | 1.639799 / 34.46 | element 2 |
| 4 | -1.111 | 0.35 | 1.804398 / 39.59 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.035 | air | stop |
| 7 | infinity | 0.972 | 1.620408 / 60.3 | element 4 |
| 8 | -1.752 | 0.2 | air |  |
| 9 | 3.565 | 1.15 | 1.754999 / 52.32 | element 5 |
| 10 | -1.086 | 0.4 | 1.84666 / 23.78 | element 6 |
| 11 | -3.774 | 0.429 | air |  |
| 12 | infinity | 3 | 1.559196 / 53.9 |  |
| 13 | infinity | 0.3 | 1.516329 / 64.1 |  |
| 14 | infinity | -0.000049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.305 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.389 | mm | 0.00956 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.385 deg | 1.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, radii, distance to the image, object distance.
- Designed for an object 10 mm from the first lens (the patent gives a spherical object surface,
  without its radius); the printed back focus is the paraxial one for infinity. The stop aperture
  diameter is 0.4 mm.
