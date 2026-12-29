# Zoom lens, 6 elements, 36 mm, f/4.1

- lens: US5452134A/embodiment-2
- source: US5452134A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 4.1
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 6
elements with spherical surfaces only. The focal length is 36 mm at f/4.1, with a half field of 32.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.65 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.0055 | 1.8 | 1.772789 / 49.45 | element 1 |
| 2 | 18.3572 | 6.7333 | air |  |
| 3 | 22.9642 | 2.1 | 1.860741 / 23.01 | element 2 |
| 4 | 31.0612 | 24.2859 | air |  |
| 5 | 26.6262 | 3.1 | 1.58913 / 61.09 | element 3 |
| 6 | -77.2457 | 1.3 | air |  |
| 7 | 18.3947 | 5.2 | 1.5168 / 64.1 | element 4 |
| 8 | 150.8155 | 0.75 | air |  |
| 9 | -54.8703 | 3.4 | 1.7552 / 27.61 | element 5 |
| 10 | 16.9453 | 2.1 | air |  |
| 11 | -403.5986 | 2.45 | 1.68893 / 31.08 | element 6 |
| 12 | -26.759 | 45.298217 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 45.29808 | mm | 0.181 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
