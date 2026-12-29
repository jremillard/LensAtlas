# Zoom lens, 7 elements, 36 mm, f/3.9

- lens: US5452134A/embodiment-4
- source: US5452134A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.9
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 7
elements with spherical surfaces only. The focal length is 36 mm at f/3.9, with a half field of 32.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 13.18737 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9956 | 1.6 | 1.772789 / 49.45 | element 1 |
| 2 | 19.1 | 0.06 | 1.49712 / 55.86 | element 2 |
| 3 | 18.5101 | 7.6 | air |  |
| 4 | 23.4458 | 2.5 | 1.860741 / 23.01 | element 3 |
| 5 | 30.723 | 26.37475 | air |  |
| 6 | 26.7554 | 3.25 | 1.58913 / 61.09 | element 4 |
| 7 | -90.4215 | 1.5 | air |  |
| 8 | 19.2914 | 5.2 | 1.5168 / 64.1 | element 5 |
| 9 | 156.1833 | 0.75 | air |  |
| 10 | -53.4296 | 3.4 | 1.7552 / 27.61 | element 6 |
| 11 | 17.9342 | 2.1 | air |  |
| 12 | -348.0171 | 2.45 | 1.68893 / 31.08 | element 7 |
| 13 | -26.3312 | 46.718495 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 46.71849 | mm | 0.187 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
