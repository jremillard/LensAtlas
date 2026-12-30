# Camera lens, 6 elements, 100 mm, f/2.5

- lens: US4311367A/embodiment-1
- source: US4311367A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 28
- magnification: -0.03333
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.5, with a half field of 28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3014.32 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.045 | 7.425 | 1.50137 / 56.5 | element 1 |
| 2 | 48.015 | 33.908 | air |  |
| 3 | 73.755 | 17.325 | 1.78797 / 47.5 | element 2 |
| 4 | -275.468 | 21.533 | air |  |
| 5 | -62.865 | 7.425 | 1.75692 / 31.7 | element 3 |
| 6 | 132.908 | 2.871 | air |  |
| 7 | -175.725 | 1.98 | 1.7847 / 26.1 | element 4 |
| 8 | 309.375 | 9.034 | 1.78797 / 47.5 | element 5 |
| 9 | -51.975 | 9.405 | air |  |
| 10 | 371.25 | 7.425 | 1.78797 / 47.5 | element 6 |
| 11 | -210.798 | 101.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 98.547 | mm | 0.394 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.03333, like the distance of the
  image.
- Misprint corrected: the radius of surface 5 is printed as 62.865 and taken as -62.865. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
- Stop: the text puts it between surfaces 4 and 5, but does not print the distance.
