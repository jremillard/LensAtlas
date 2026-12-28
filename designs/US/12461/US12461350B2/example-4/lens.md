# Telephoto lens, 7 elements, 134.5 mm, f/2.05

- lens: US12461350B2/example-4
- source: US12461350B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.5
- f_number: 2.05
- half_field_deg: 9.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 7 elements with spherical surfaces only. The focal
length is 134.5 mm at f/2.05, with a half field of 9.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.1145 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.63 | 14 | 1.6524 / 55.27 | element 1 |
| 2 | -478.9193 | 3 | 1.60342 / 38.03 | element 2 |
| 3 | 617.6279 | 6.825 | air |  |
| 4 | 48.2184 | 8 | 1.71999 / 50.27 | element 3 |
| 5 | 100.0115 | 3.34 | air |  |
| 6 | 527.3219 | 3 | 1.75692 / 31.59 | element 4 |
| 7 | 34.1526 | 10 | air |  |
| 8 | infinity | 31.171 | air | stop |
| 9 | -36.985 | 3 | 1.68893 / 31.16 | element 5 |
| 10 | -446.7241 | 6.454 | air |  |
| 11 | -224.0071 | 5.3 | 1.76684 / 46.78 | element 6 |
| 12 | -47.0811 | 1 | air |  |
| 13 | 122.1049 | 4.011 | 1.795 / 45.31 | element 7 |
| 14 | -311.1802 | 63.499235 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.5 | mm | 0.538 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 63.5 | mm | 0.254 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.1145 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
