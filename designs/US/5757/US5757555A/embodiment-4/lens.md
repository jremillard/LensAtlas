# Camera lens, 8 elements, 392 mm, f/5.6

- lens: US5757555A/embodiment-4
- source: US5757555A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 392
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has 8
elements with spherical surfaces only. The focal length is 392 mm at f/5.6. The table gives it
focused at infinity and at one near distance, to a magnification of -0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 |
|---|---|---|---|
| 1 | infinity | 76.26197 | 26.4219 |
| 2 | 3620.4208 | 97.50104 | 5.18283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.8065 | 4 | 1.79631 / 40.9 | element 1 |
| 2 | 130.7975 | 8 | 1.49782 / 82.52 | element 2 |
| 3 | -1326.9075 | 65.6 | air |  |
| 4 | 68.3567 | 2.9 | 1.796681 / 45.37 | element 3 |
| 5 | 49.2108 | 8 | 1.49782 / 82.52 | element 4 |
| 6 | 105.2777 | d6 | air |  |
| 7 | -81.8722 | 4 | 1.69911 / 27.83 | element 5 |
| 8 | -63.2821 | 8.6 | air |  |
| 9 | -67.0852 | 3 | 1.4645 / 65.77 | element 6 |
| 10 | 95.7616 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 235.1209 | 5 | 1.518601 / 69.98 | element 7 |
| 13 | -62.7891 | 3.9 | 1.772789 / 49.45 | element 8 |
| 14 | -96.5075 | 161.593096 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 392 | mm | 1.57 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 161.5928 | mm | 0.646 | printed | lens table of Embodiment 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 161.593 | mm | 0.65 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.11653 |  | 0.0012 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 10 of the patent change with the object distance. The table gives all
  printed settings.
- The table prints Bf = 169.5928 for the near setting. This is a misprint of 161.5928, the value for
  infinity: with it the image and the printed magnification follow.
