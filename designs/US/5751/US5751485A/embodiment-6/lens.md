# Telephoto lens, 11 elements, 200 mm, f/4.03

- lens: US5751485A/embodiment-6
- source: US5751485A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 200
- f_number: 4.03
- half_field_deg: 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Lens capable of short distance photographing
with vibration reduction function". It has 11 elements with spherical surfaces only. The focal
length is 200 mm at f/4.03, with a half field of 6.12 degrees. The table gives it focused at
infinity and at one near distance, to a magnification of -0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 |
|---|---|---|---|
| 1 | infinity | 22.29075 | 29.58233 |
| 2 | 499.08 | 47.29075 | 4.58233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.12 | 8.1 | 1.52 / 69.98 | element 1 |
| 2 | -244.48 | 0.5 | air |  |
| 3 | 97.64 | 8.5 | 1.52 / 69.98 | element 2 |
| 4 | -107.23 | 0.7 | air |  |
| 5 | -103.74 | 2.4 | 1.69895 / 30.04 | element 3 |
| 6 | 1192.6899 | d6 | air |  |
| 7 | -110.57 | 4 | 1.72825 / 28.34 | element 4 |
| 8 | -55.67 | 2 | 1.5168 / 64.1 | element 5 |
| 9 | 210.74 | 2.5 | air |  |
| 10 | -211.96 | 2 | 1.72825 / 28.34 | element 6 |
| 11 | -97.7 | 2 | 1.5168 / 64.1 | element 7 |
| 12 | 53.5071 | d12 | air |  |
| 13 | -140.6472 | 1.5 | 1.59507 / 35.51 | element 8 |
| 14 | 84.3489 | 5 | 1.61272 / 58.54 | element 9 |
| 15 | -58.5014 | 45.2 | air |  |
| 16 | 99.1934 | 6 | 1.62041 / 60.14 | element 10 |
| 17 | 57107.6968 | 10 | air |  |
| 18 | 172.1229 | 2.5 | 1.77279 / 49.45 | element 11 |
| 19 | 79.4832 | 65.472626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.4727 | mm | 0.262 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands inside the third group, behind surface 12. The table does not
  print its place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 12 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
