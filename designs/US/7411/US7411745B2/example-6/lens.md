# Telephoto lens, 13 elements, 195 mm, f/1.84

- lens: US7411745B2/example-6
- source: US7411745B2
- example: Example 6, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 1.84
- half_field_deg: 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Large-aperture-ratio internal focusing
telephoto lens". It has 13 elements with spherical surfaces only. The focal length is 195 mm at
f/1.84, with a half field of 6.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.295 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.937 | 14 | 1.44679 / 91 | element 1 |
| 2 | -1455.324 | 0.3 | air |  |
| 3 | 130.503 | 18 | 1.44679 / 91 | element 2 |
| 4 | -317.488 | 4 | 1.5168 / 64.1 | element 3 |
| 5 | 184.98 | 0.3 | air |  |
| 6 | 88.964 | 16 | 1.44679 / 91 | element 4 |
| 7 | -1042.781 | 4 | 1.5168 / 64.1 | element 5 |
| 8 | 171.068 | 27 | air |  |
| 9 | 69.668 | 3 | 1.61266 / 44.4 | element 6 |
| 10 | 33.038 | 17 | 1.49782 / 82.5 | element 7 |
| 11 | 215.342 | 4.2055 | air |  |
| 12 | 112.059 | 3 | 1.67025 / 57.5 | element 8 |
| 13 | 49.241 | 9 | air |  |
| 14 | -98.743 | 6 | 1.80454 / 39.6 | element 9 |
| 15 | -38.09 | 3 | 1.64 / 60 | element 10 |
| 16 | 52.817 | 13.1103 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 97.182 | 5 | 1.77279 / 49.5 | element 11 |
| 19 | -115.042 | 3.5 | air |  |
| 20 | -40.783 | 3 | 1.75692 / 31.6 | element 12 |
| 21 | -85.521 | 5 | air |  |
| 22 | -459.644 | 5 | 1.64 / 60 | element 13 |
| 23 | -51.425 | 57.876667 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 57.8766 | mm | 0.232 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1235, like the distance of the
  image.
- The space after surface 11, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1235)
  the patent prints 13.3625 and 3.9533 for the two variable spaces, and a back focus of 57.7793.
