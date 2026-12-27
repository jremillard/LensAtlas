# Camera lens, 5 elements, 36.05 mm, f/2.92

- lens: US8867146B2/example-2
- source: US8867146B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 2.92
- half_field_deg: 31.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 5 elements with spherical surfaces
only. The focal length is 36.05 mm at f/2.92, with a half field of 31.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.846 | 2.2 | 1.6779 / 54.89 | element 1 |
| 2 | 12.504 | 2 | air |  |
| 3 | 18.8091 | 2.3 | 1.883 / 40.76 | element 2 |
| 4 | 58.5951 | 0.7 | air |  |
| 5 | infinity | 3.3 | air |  |
| 6 | infinity | 4.0805 | air | stop |
| 7 | infinity | 3.25 | air |  |
| 8 | -11.661 | 1.95 | 1.8081 / 22.76 | element 3 |
| 9 | -28.139 | 5.35 | 1.755 / 52.32 | element 4 |
| 10 | -14.0532 | 0.2 | air |  |
| 11 | 96.6797 | 4.6 | 1.59319 / 67.05 | element 5 |
| 12 | -45.3228 | 38.2938 | air |  |
| 13 | infinity | 2 | 1.5168 / 64.12 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 41.39 | mm | 0.166 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.47 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 20.3131). The patent means something else, or the number was misread.
