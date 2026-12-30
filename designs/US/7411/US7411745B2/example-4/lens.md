# Telephoto lens, 12 elements, 195 mm, f/1.84

- lens: US7411745B2/example-4
- source: US7411745B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 1.84
- half_field_deg: 6.31
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Large-aperture-ratio internal focusing
telephoto lens". It has 12 elements with spherical surfaces only. The focal length is 195 mm at
f/1.84, with a half field of 6.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.373 | 14 | 1.44679 / 91 | element 1 |
| 2 | 634.973 | 0.3 | air |  |
| 3 | 100.557 | 18 | 1.44679 / 91 | element 2 |
| 4 | 2343.087 | 0.3 | air |  |
| 5 | 84.18 | 17 | 1.44679 / 91 | element 3 |
| 6 | -509.858 | 4 | 1.72 / 50.2 | element 4 |
| 7 | 123.04 | 16.59 | air |  |
| 8 | 62.303 | 3 | 1.744 / 45 | element 5 |
| 9 | 32.7 | 16 | 1.49782 / 82.5 | element 6 |
| 10 | 114.57 | 5.1 | air |  |
| 11 | 492.13 | 3 | 1.5186 / 70 | element 7 |
| 12 | 39.547 | 9 | air |  |
| 13 | -129.752 | 6 | 1.80454 / 39.6 | element 8 |
| 14 | -38.25 | 3 | 1.6968 / 55.6 | element 9 |
| 15 | 88.691 | 10.4923 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 154.926 | 4.2 | 1.6968 / 55.6 | element 10 |
| 18 | -121.58 | 2.4 | air |  |
| 19 | -52.065 | 3 | 1.75692 / 31.6 | element 11 |
| 20 | -89.553 | 5 | air |  |
| 21 | 141.244 | 5.4 | 1.64 / 60 | element 12 |
| 22 | -87.541 | 59.848993 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 59.8526 | mm | 0.239 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1255, like the distance of the
  image.
- The space after surface 10, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1255)
  the patent prints 14.3665 and 1.2258 for the two variable spaces, and a back focus of 59.8821.
