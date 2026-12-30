# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4448497A/embodiment-3
- source: US4448497A
- example: Embodiment 3, in text.md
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
- Stop: 15.6977 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.771 | 9.3023 | 1.79668 / 45.5 | element 1 |
| 2 | 666.157 | 0.1938 | air |  |
| 3 | 52.936 | 9.1085 | 1.78797 / 47.5 | element 2 |
| 4 | 84.525 | 2.7132 | air |  |
| 5 | 152.076 | 5.2326 | 1.6727 / 32.2 | element 3 |
| 6 | 35.322 | 31.3954 | air |  |
| 7 | -34.07 | 2.1318 | 1.74 / 28.3 | element 4 |
| 8 | -5813.951 | 12.2093 | 1.77279 / 49.4 | element 5 |
| 9 | -56.597 | 0.3876 | air |  |
| 10 | -146.506 | 8.3333 | 1.78797 / 47.5 | element 6 |
| 11 | -58.186 | 0.1938 | air |  |
| 12 | 264.221 | 5.2326 | 1.78797 / 47.5 | element 7 |
| 13 | -258.486 | 74.090425 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 132.6 | mm | 1.06 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 159.5 | mm | 1.28 | printed | lens table of Embodiment 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 117.6 | mm | 0.941 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.1 | mm | 0.296 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
