# Camera lens, 7 elements, 85 mm, f/1.43

- lens: US5627686A/embodiment-3
- source: US5627686A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large-aperture medium-range telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 85 mm at f/1.43, with a
half field of 14.3 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d2 | d6 | d13 |
|---|---|---|---|---|
| 1 | infinity | 2 | 28.4 | 38.201468 |
| 2 | 2475.4 | 1.9142 | 24.1964 | 42.490868 |
| 3 | 739.18 | 1.0876 | 16.2781 | 51.235668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.8766 | 12.1831 | 1.64 / 60.04 | element 1 |
| 2 | 462.1476 | d2 | air |  |
| 3 | 34.9322 | 7.3 | 1.84042 / 43.34 | element 2 |
| 4 | 66.8348 | 2.2 | air |  |
| 5 | 160.2959 | 2.4 | 1.74 / 28.19 | element 3 |
| 6 | 22.8649 | d6 | air |  |
| 7 | -27.7635 | 1.8 | 1.7495 / 35.19 | element 4 |
| 8 | -406.9941 | 0.3 | air |  |
| 9 | -182.516 | 8.8635 | 1.84042 / 43.34 | element 5 |
| 10 | -27.4839 | 2 | 1.65128 / 38.2 | element 6 |
| 11 | -39.2876 | 0.2 | air |  |
| 12 | 76.3344 | 4.9693 | 1.6968 / 55.61 | element 7 |
| 13 | -139.8431 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2 | mm | 0.153 | printed | lens table of Embodiment 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 42.4909 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.0333 |  | 0.0006 | printed | lens table of Embodiment 3 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 51.2357 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| magnification_3 | magnification | position 3 | -0.1076 |  | 0.0011 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 2, 6 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 2586.22 and 850 mm. The object
  distance from surface 1 follows from it.
- Stop: the text puts it in front of the first lens of the third lens unit. It does not say at what
  distance, so surface 7 next to it is used.
