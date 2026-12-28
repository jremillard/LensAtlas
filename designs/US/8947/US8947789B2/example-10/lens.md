# Wide-angle lens, 6 elements, 1.226 mm, f/6.64

- lens: US8947789B2/example-10
- source: US8947789B2
- example: Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.226
- f_number: 6.64
- half_field_deg: 67.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 1.226 mm at f/6.64, with a half
field of 67.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.59 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.882998 / 40.8 | element 1 |
| 2 | 0.797 | 0.3 | air |  |
| 3 | 3.067 | 1.1 | 1.647689 / 33.79 | element 2 |
| 4 | -1.2 | 0.35 | 1.834807 / 42.71 | element 3 |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.035 | air | stop |
| 7 | infinity | 0.8 | 1.713003 / 53.9 | element 4 |
| 8 | -1.591 | 0.183 | air |  |
| 9 | 3.945 | 1.15 | 1.743198 / 49.34 | element 5 |
| 10 | -1.156 | 0.4 | 1.92286 / 18.9 | element 6 |
| 11 | -3.433 | 0.428 | air |  |
| 12 | infinity | 3.5 | 1.559196 / 53.9 |  |
| 13 | infinity | 0.3 | 1.516329 / 64.1 |  |
| 14 | infinity | 0.000498 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.226 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.728 | mm | 0.0109 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 67.59 deg | 1.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, radii, distance to the image, object distance.
- Designed for an object 10 mm from the first lens; the printed back focus is the paraxial one for
  infinity. The stop aperture diameter is 0.41 mm.
