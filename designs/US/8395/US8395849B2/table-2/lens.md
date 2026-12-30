# Camera lens, 9 elements, 40 mm, f/3.79

- lens: US8395849B2/table-2
- source: US8395849B2
- example: Table 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40
- f_number: 3.79
- half_field_deg: 20.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/3.79, with a half field of 20.55 degrees. The table gives it
focused at infinity and at 2 near distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d14 |
|---|---|---|---|
| 1 | infinity | 0.9999 | 1 |
| 2 | 79.767 | 3.2879 | 14.1 |
| 3 | 37.887 | 5.3436 | 26.153 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -106.8278 | 1.85 | 1.744 / 44.79 | element 1 |
| 2 | 25.6391 | 1 | air |  |
| 3 | 95.5375 | 2.6 | 1.78472 / 25.68 | element 2 |
| 4 | -127.7017 | d4 | air |  |
| 5 | 48.2706 | 6.1 | 1.7725 / 49.6 | element 3 |
| 6 | -21.3213 | 1.5 | 1.54814 / 45.78 | element 4 |
| 7 | -73.4809 | 2.5 | air |  |
| 8 | infinity | 7.96 | air | stop |
| 9 | -12.2937 | 1.4 | 1.74077 / 27.79 | element 5 |
| 10 | 6776.3938 | 1.4 | air |  |
| 11 | -33.3157 | 3 | 1.6516 / 58.55 | element 6 |
| 12 | -14.865 | 0.24 | air |  |
| 13 | 158762.6337 | 3.5 | 1.741 / 52.64 | element 7 |
| 14 | -21.9061 | d14 | air |  |
| 15 | 73.6737 | 1.6 | 1.71999 / 50.24 | element 8 |
| 16 | 36.6378 | 3.2 | air |  |
| 17 | -95.7156 | 3 | 1.60342 / 38.02 | element 9 |
| 18 | -46.6605 | 40.138022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.137 | mm | 0.161 | printed | lens table of Table 2 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Table 2 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 14 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
