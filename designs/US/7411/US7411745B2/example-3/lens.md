# Telephoto lens, 13 elements, 195 mm, f/1.84

- lens: US7411745B2/example-3
- source: US7411745B2
- example: Example 3, in text.md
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
| 1 | infinity | 5.5 | 15.5239 | 59.460973 |
| 2 | 1679.5 | 15.0995 | 5.9244 | 59.442073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.204 | 20 | 1.49782 / 82.6 | element 1 |
| 2 | -630.89 | 0.3 | air |  |
| 3 | 88.701 | 21 | 1.49782 / 82.6 | element 2 |
| 4 | -270.095 | 4 | 1.7481 / 52.3 | element 3 |
| 5 | 128.345 | 15.39 | air |  |
| 6 | 71.441 | 8 | 1.44679 / 91 | element 4 |
| 7 | 174.32 | 1 | air |  |
| 8 | 74.005 | 3 | 1.7481 / 52.3 | element 5 |
| 9 | 34.121 | 15 | 1.49782 / 82.6 | element 6 |
| 10 | 126.546 | d10 | air |  |
| 11 | -957.711 | 4.8 | 1.80454 / 39.6 | element 7 |
| 12 | -100.138 | 3 | 1.51454 / 54.6 | element 8 |
| 13 | 55.554 | 8 | air |  |
| 14 | -109.151 | 6 | 1.80384 / 33.9 | element 9 |
| 15 | -51.923 | 3 | 1.6228 / 57 | element 10 |
| 16 | 54.98 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 111.154 | 4.5 | 1.7481 / 52.3 | element 11 |
| 19 | -121.699 | 2.7 | air |  |
| 20 | -49.128 | 3 | 1.72825 / 28.5 | element 12 |
| 21 | -104.898 | 8 | air |  |
| 22 | 413.276 | 5 | 1.64 / 60.1 | element 13 |
| 23 | -69.215 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 195 | mm | 0.78 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.4575 | mm | 0.238 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.1258 |  | 0.0013 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1258, like the distance of the
  image.
- The spaces after surface 10, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1258)
  the patent prints 15.0995 and 5.9244 for the two variable spaces, and a back focus of 59.4386.
