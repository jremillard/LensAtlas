# Camera lens, 7 elements, 392 mm, f/5.6

- lens: US5757555A/embodiment-5
- source: US5757555A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 7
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

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has 7
elements with spherical surfaces only. The focal length is 392 mm at f/5.6. The table gives it
focused at infinity and at one near distance, to a magnification of -0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 |
|---|---|---|---|
| 1 | infinity | 100.894 | 25.11067 |
| 2 | 3638.4372 | 122.49994 | 3.50473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.3844 | 4 | 1.79631 / 40.9 | element 1 |
| 2 | 117.9741 | 8 | 1.49782 / 82.52 | element 2 |
| 3 | 4017.8299 | 55 | air |  |
| 4 | 82.2963 | 2.9 | 1.79631 / 40.9 | element 3 |
| 5 | 55.4783 | 8 | 1.518601 / 69.98 | element 4 |
| 6 | 131.2989 | d6 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -76.3192 | 3.3 | 1.860741 / 23.01 | element 5 |
| 9 | -65.6282 | 9.9 | air |  |
| 10 | -80.1658 | 2.4 | 1.5168 / 64.1 | element 6 |
| 11 | 76.8116 | d11 | air |  |
| 12 | 129.3711 | 4 | 1.49782 / 82.52 | element 7 |
| 13 | -129.4865 | 129.324384 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 392 | mm | 1.57 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 129.3239 | mm | 0.517 | printed | lens table of Embodiment 5 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 129.324 | mm | 0.52 | printed | lens table of Embodiment 5 in text.md |
| magnification_2 | magnification | position 2 | -0.11618 |  | 0.0012 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 11 of the patent change with the object distance. The table gives all
  printed settings.
