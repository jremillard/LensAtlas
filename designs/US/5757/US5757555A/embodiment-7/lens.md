# Camera lens, 7 elements, 392 mm, f/5.6

- lens: US5757555A/embodiment-7
- source: US5757555A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has 7
elements with spherical surfaces only. The focal length is 392 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.9976 | 4 | 1.748099 / 52.3 | element 1 |
| 2 | 91.0722 | 9 | 1.49782 / 82.52 | element 2 |
| 3 | -43479.007 | 44.8 | air |  |
| 4 | 84.5144 | 2.9 | 1.79631 / 40.9 | element 3 |
| 5 | 57.3091 | 8 | 1.518601 / 69.98 | element 4 |
| 6 | 120.9867 | 70.48853 | air |  |
| 7 | -114.1307 | 5 | 1.860741 / 23.01 | element 5 |
| 8 | -94.8176 | 1.2 | air |  |
| 9 | -141.5534 | 3.6 | 1.5168 / 64.1 | element 6 |
| 10 | 97.7157 | 26.16397 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 201.8588 | 5 | 1.49782 / 82.52 | element 7 |
| 13 | -187.3094 | 194.385448 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 194.3864 | mm | 0.778 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
