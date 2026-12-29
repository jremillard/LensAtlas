# Zoom lens, 6 elements, 36 mm, f/3.9

- lens: US5452134A/embodiment-3
- source: US5452134A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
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

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 6
elements with spherical surfaces only. The focal length is 36 mm at f/3.9, with a half field of 32.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.75 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9095 | 1.6 | 1.772789 / 49.45 | element 1 |
| 2 | 18.6783 | 7.6 | air |  |
| 3 | 23.4846 | 2.5 | 1.860741 / 23.01 | element 2 |
| 4 | 30.8545 | 26.37479 | air |  |
| 5 | 26.7679 | 3.25 | 1.58913 / 61.09 | element 3 |
| 6 | -89.6578 | 1.5 | air |  |
| 7 | 19.2836 | 5.2 | 1.5168 / 64.1 | element 4 |
| 8 | 155.2722 | 0.75 | air |  |
| 9 | -53.3715 | 3.4 | 1.7552 / 27.61 | element 5 |
| 10 | 17.9215 | 2.1 | air |  |
| 11 | -342.3326 | 2.45 | 1.68893 / 31.08 | element 6 |
| 12 | -26.3265 | 46.705807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 46.70559 | mm | 0.187 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
