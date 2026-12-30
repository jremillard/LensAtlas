# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US5640277A/embodiment-7
- source: US5640277A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture medium telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 85 mm at f/1.43. The table gives it
focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d16 |
|---|---|---|---|
| 1 | infinity | 17.6994 | 1.0996 |
| 2 | 836.12 | 6.8809 | 11.9181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.2636 | 10.6 | 1.603 / 65.42 | element 1 |
| 2 | 384.9799 | 0.2 | air |  |
| 3 | 41.2922 | 7.8 | 1.80411 / 46.55 | element 2 |
| 4 | 69.1722 | 4.8 | air |  |
| 5 | 104.8255 | 2.4 | 1.71736 / 29.46 | element 3 |
| 6 | 28.3235 | d6 | air |  |
| 7 | 46.1595 | 5 | 1.80454 / 39.61 | element 4 |
| 8 | 221.8871 | 2.3 | air |  |
| 9 | -85.5016 | 2.2 | 1.64831 / 33.75 | element 5 |
| 10 | 43.6253 | 4 | air |  |
| 11 | infinity | 3.4 | air | stop |
| 12 | -52.057 | 2 | 1.6727 / 32.17 | element 6 |
| 13 | 66.5098 | 9 | 1.86994 / 39.82 | element 7 |
| 14 | -57.0184 | 0.2 | air |  |
| 15 | 92.9245 | 4 | 1.78797 / 47.47 | element 8 |
| 16 | -197.5026 | d16 | air |  |
| 17 | -298.8146 | 2 | 1.77279 / 49.45 | element 9 |
| 18 | -229.8009 | 38.1197 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.12 | mm | 0.152 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
