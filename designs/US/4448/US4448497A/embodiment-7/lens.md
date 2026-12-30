# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4448497A/embodiment-7
- source: US4448497A
- example: Embodiment 7, in text.md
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
- Stop: 14.5349 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.899 | 9.8837 | 1.79668 / 45.5 | element 1 |
| 2 | 469.364 | 0.1938 | air |  |
| 3 | 49.769 | 9.1085 | 1.79631 / 41 | element 2 |
| 4 | 73.514 | 2.9457 | air |  |
| 5 | 131.329 | 2.3256 | 1.69895 / 30.1 | element 3 |
| 6 | 34.2 | 29.0698 | air |  |
| 7 | -34.244 | 1.938 | 1.74077 / 27.6 | element 4 |
| 8 | -775.194 | 12.4031 | 1.77279 / 49.4 | element 5 |
| 9 | -58.357 | 0.3876 | air |  |
| 10 | -175 | 8.3333 | 1.78797 / 47.5 | element 6 |
| 11 | -59.136 | 0.1938 | air |  |
| 12 | 347.14 | 5.0388 | 1.79668 / 45.5 | element 7 |
| 13 | -246.935 | 74.119045 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 117.7 | mm | 0.942 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 165.4 | mm | 1.32 | printed | lens table of Embodiment 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 109.9 | mm | 0.879 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.1 | mm | 0.296 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
