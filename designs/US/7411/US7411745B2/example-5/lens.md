# Telephoto lens, 13 elements, 195 mm, f/1.84

- lens: US7411745B2/example-5
- source: US7411745B2
- example: Example 5, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 195
- f_number: 1.84
- half_field_deg: 6.31
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Large-aperture-ratio internal focusing
telephoto lens". It has 13 elements with spherical surfaces only. The focal length is 195 mm at
f/1.84, with a half field of 6.31 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d16 | d23 |
|---|---|---|---|---|
| 1 | infinity | 2.2542 | 14.6713 | 58.396342 |
| 2 | 1681.4 | 11.4112 | 5.5143 | 58.673842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.264 | 14.5 | 1.44679 / 91 | element 1 |
| 2 | -521.402 | 0.3 | air |  |
| 3 | 100.946 | 19 | 1.49782 / 82.5 | element 2 |
| 4 | -521.111 | 4 | 1.80411 / 46.5 | element 3 |
| 5 | 206.174 | 0.3 | air |  |
| 6 | 75 | 13 | 1.44679 / 91 | element 4 |
| 7 | 224.616 | 20.5 | air |  |
| 8 | 78.529 | 3 | 1.7481 / 52.3 | element 5 |
| 9 | 34.031 | 16 | 1.49782 / 82.5 | element 6 |
| 10 | 157.98 | d10 | air |  |
| 11 | 1149.808 | 5.5 | 1.65844 / 50.8 | element 7 |
| 12 | -93.571 | 3 | 1.48749 / 70.4 | element 8 |
| 13 | 46.808 | 8 | air |  |
| 14 | -106.788 | 4 | 1.80518 / 25.4 | element 9 |
| 15 | -63.094 | 2.5 | 1.6172 / 54 | element 10 |
| 16 | 55.618 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 105.988 | 5 | 1.6968 / 55.6 | element 11 |
| 19 | -99.126 | 2.5 | air |  |
| 20 | -53.922 | 3 | 1.75692 / 31.6 | element 12 |
| 21 | -149.832 | 5 | air |  |
| 22 | 214.832 | 5 | 1.64 / 60 | element 13 |
| 23 | -74.855 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 195 | mm | 0.78 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.3952 | mm | 0.234 | printed | lens table of Example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.124 |  | 0.0019 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.124, like the distance of the
  image.
- The spaces after surface 10, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1240)
  the patent prints 11.4112 and 5.5143 for the two variable spaces, and a back focus of 58.6727.
