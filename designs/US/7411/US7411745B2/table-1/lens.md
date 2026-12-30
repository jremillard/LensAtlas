# Telephoto lens, 13 elements, 195 mm, f/2

- lens: US7411745B2/table-1
- source: US7411745B2
- example: Table 1, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 195
- f_number: 2
- half_field_deg: 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Large-aperture-ratio internal focusing
telephoto lens". It has 13 elements with spherical surfaces only. The focal length is 195 mm at f/2,
with a half field of 6.29 degrees. The table gives it focused at infinity and at one near distance,
to a magnification of -0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.295 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d16 | d23 |
|---|---|---|---|---|
| 1 | infinity | 19 | 15.541 | 64.705072 |
| 2 | 1680.1 | 26.8726 | 7.6684 | 64.758572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.7528 | 13 | 1.49782 / 82.5 | element 1 |
| 2 | 611.7092 | 0.3 | air |  |
| 3 | 95.4761 | 21 | 1.49782 / 82.6 | element 2 |
| 4 | -551.5251 | 4 | 1.7335 / 51.1 | element 3 |
| 5 | 172.3337 | 1 | air |  |
| 6 | 85.7595 | 10 | 1.49782 / 82.5 | element 4 |
| 7 | 227.7262 | 1 | air |  |
| 8 | 84.075 | 3 | 1.77279 / 49.5 | element 5 |
| 9 | 40.7485 | 22 | 1.49782 / 82.5 | element 6 |
| 10 | 718.7147 | d10 | air |  |
| 11 | -280.356 | 4 | 1.80384 / 33.9 | element 7 |
| 12 | -88.3062 | 3 | 1.67025 / 57.5 | element 8 |
| 13 | 65.1793 | 4 | air |  |
| 14 | -240.8586 | 7 | 1.84042 / 43.4 | element 9 |
| 15 | -40.661 | 3 | 1.64 / 60.1 | element 10 |
| 16 | 48.0239 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 87.9799 | 5 | 1.7481 / 52.3 | element 11 |
| 19 | -135.744 | 2.6 | air |  |
| 20 | -45 | 3 | 1.79504 / 28.6 | element 12 |
| 21 | -107.1007 | 3 | air |  |
| 22 | -362.7077 | 4.5 | 1.67025 / 57.5 | element 13 |
| 23 | -52.8708 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 195 | mm | 0.78 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.7048 | mm | 0.259 | printed | lens table of Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.1239 |  | 0.0012 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1239, like the distance of the
  image.
- The spaces after surface 10, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- The spaces are those for an object at infinity. For the closest distance (magnification -0.1239)
  the patent prints 26.8726 and 7.6684 for the two variable spaces, and a back focus of 64.7583.
