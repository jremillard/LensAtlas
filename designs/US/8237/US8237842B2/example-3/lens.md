# Wide-angle lens, 6 elements, 10 mm, f/2

- lens: US8237842B2/example-3
- source: US8237842B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 6 elements with spherical surfaces only. The focal length is 10 mm at
f/2, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.96976 | 5.27549 | 1.882997 / 40.766 | element 1 |
| 2 | 20.27548 | 11.03457 | air |  |
| 3 | infinity | 4.39624 | 1.5168 / 64.103 | element 2 |
| 4 | 12.0589 | 9.67174 | air |  |
| 5 | 46.09022 | 13.62836 | 1.92286 / 20.881 | element 3 |
| 6 | -46.09022 | 2.63775 | air |  |
| 7 | infinity | 2.85756 | air | stop |
| 8 | infinity | 3.95662 | 1.945944 / 17.984 | element 4 |
| 9 | 15.2154 | 15.38685 | 1.712995 / 53.868 | element 5 |
| 10 | -27.6027 | 0.43962 | air |  |
| 11 | 34.72989 | 10.99061 | 1.882997 / 40.766 | element 6 |
| 12 | infinity | 18.57039 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 12.4949 | mm | 0.25 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
