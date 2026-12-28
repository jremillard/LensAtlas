# Telephoto lens, 11 elements, 48.504 mm, f/2.84

- lens: US10788653B2/example-3
- source: US10788653B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.504
- f_number: 2.84
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 48.504 mm at f/2.84, with a half
field of 10.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.93229 | 4.641 | 1.56585 / 42.65 | element 1 |
| 2 | 533.63772 | 0.2 | air |  |
| 3 | 20.1795 | 2.904 | 1.69228 / 56.89 | element 2 |
| 4 | 44.42156 | 1.01 | 1.54934 / 55.62 | element 3 |
| 5 | 11.03562 | 5.417 | air |  |
| 6 | infinity | 6.563 | air | stop |
| 7 | -11.3307 | 3.643 | 1.8049 / 32.24 | element 4 |
| 8 | 119.54281 | 4.318 | 1.497 / 81.54 | element 5 |
| 9 | -18.5293 | 1.061 | air |  |
| 10 | -119.93787 | 3.929 | 1.59522 / 67.73 | element 6 |
| 11 | -18.43767 | 0.2 | air |  |
| 12 | 86.60998 | 2.464 | 1.70508 / 56.25 | element 7 |
| 13 | -99.34469 | 0.2 | air |  |
| 14 | 31.56318 | 2.578 | 1.70483 / 56.26 | element 8 |
| 15 | 120.87796 | 2.432 | air |  |
| 16 | 53.75975 | 1 | 1.90366 / 31.31 | element 9 |
| 17 | 13.86273 | 4.525 | air |  |
| 18 | 108.54421 | 2.47 | 1.95906 / 17.47 | element 10 |
| 19 | -117.86384 | 11.379 | air |  |
| 20 | -22.5728 | 6 | 1.74697 / 53.3 | element 11 |
| 21 | -17.35146 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 7.432 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.504 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.091 | mm | 0.0724 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
