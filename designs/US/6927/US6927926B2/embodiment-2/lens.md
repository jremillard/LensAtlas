# Telephoto lens, 12 elements, 300.008 mm, f/2.85

- lens: US6927926B2/embodiment-2
- source: US6927926B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 300.008
- f_number: 2.85
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Telephoto lens and telephoto lens apparatus
having the same". It has 12 elements with spherical surfaces only. The focal length is 300.008 mm at
f/2.85, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 300.008 | 2.85 | 2.1 | 63.4474 | 19.326 | 10.6109 | 98.362566 |
| 2 | 3000.3984 | not given | not given | not given | 78.366 | 4.4074 | 15.9866 | 92.94421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.9233 | 5 | 1.68893 / 31.07 | element 1 |
| 2 | 148 | 0.5 | air |  |
| 3 | 151.0206 | 17 | 1.497 / 81.61 | element 2 |
| 4 | -393.6157 | 1.372 | air |  |
| 5 | 146.3294 | 15.5935 | 1.497 / 81.61 | element 3 |
| 6 | 2465.3142 | 3.2396 | air |  |
| 7 | -713.5453 | 7.4334 | 1.834 / 37.16 | element 4 |
| 8 | 1542.0242 | d8 | air |  |
| 9 | -1031.4823 | 10 | 1.84666 / 23.78 | element 5 |
| 10 | -131.5347 | 3.7482 | 1.6134 / 44.27 | element 6 |
| 11 | -400.7926 | 6.0783 | air |  |
| 12 | -183.5263 | 4.1985 | 1.6968 / 55.53 | element 7 |
| 13 | 99.6614 | d13 | air |  |
| 14 | 76.1516 | 4.5846 | 1.68893 / 31.07 | element 8 |
| 15 | 55.3835 | 12 | 1.497 / 81.54 | element 9 |
| 16 | -118.0251 | d16 | air |  |
| 17 | infinity | 5.2721 | air | stop |
| 18 | -86.2238 | 5 | 1.56732 / 42.82 | element 10 |
| 19 | 117.8769 | 5 | 1.8061 / 40.92 | element 11 |
| 20 | -169.0002 | 5 | air |  |
| 21 | 63.754 | 5 | 1.6968 / 55.53 | element 12 |
| 22 | 40.9137 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 300.008 | mm | 1.2 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.105 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is for the closest distance. The patent prints the magnification there, not a focal
  length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.