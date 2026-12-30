# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4448497A/embodiment-4
- source: US4448497A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Great aperture ratio lens". It has 7 elements
with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 14.8256 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.771 | 9.8837 | 1.80218 / 44.7 | element 1 |
| 2 | 592.843 | 0.1938 | air |  |
| 3 | 50.839 | 9.6899 | 1.78797 / 47.5 | element 2 |
| 4 | 75.826 | 2.907 | air |  |
| 5 | 141.066 | 2.7132 | 1.6727 / 32.2 | element 3 |
| 6 | 34.981 | 29.6512 | air |  |
| 7 | -34.459 | 1.938 | 1.74 / 28.3 | element 4 |
| 8 | 9689.922 | 12.9845 | 1.77279 / 49.4 | element 5 |
| 9 | -56.876 | 0.3876 | air |  |
| 10 | -179.516 | 8.1395 | 1.78797 / 47.5 | element 6 |
| 11 | -60.444 | 0.1938 | air |  |
| 12 | 277.19 | 5.4264 | 1.78797 / 47.5 | element 7 |
| 13 | -331.492 | 74.089491 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 125.6 | mm | 1 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 167.2 | mm | 1.34 | printed | lens table of Embodiment 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 112.3 | mm | 0.898 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.1 | mm | 0.296 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
