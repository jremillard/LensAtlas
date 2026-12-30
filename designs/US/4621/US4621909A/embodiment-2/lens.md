# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4621909A/embodiment-2
- source: US4621909A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 51.6
- f_number: 1.4
- half_field_deg: 22.9
- magnification: -0.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Photographic lens of a great aperture ratio".
It has 7 elements with spherical surfaces only. The focal length is 51.6 mm at f/1.4, with a half
field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 360.44 from surface 1.
- Stop: 6.7 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54 | 4.5 | 1.77279 / 49.4 | element 1 |
| 2 | 3692.059 | 0.1 | air |  |
| 3 | 26.393 | 5 | 1.87739 / 38.1 | element 2 |
| 4 | 41.356 | 1.8 | air |  |
| 5 | 85.078 | 1.5 | 1.69895 / 30.1 | element 3 |
| 6 | 18.695 | 13.4 | air |  |
| 7 | -17.947 | 1.5 | 1.7552 / 27.6 | element 4 |
| 8 | -200 | 6.2 | 1.78797 / 47.5 | element 5 |
| 9 | -27.271 | 0.1 | air |  |
| 10 | -142.734 | 4.6 | 1.77279 / 49.4 | element 6 |
| 11 | -33.578 | 0.8 | air |  |
| 12 | 143 | 2.2 | 1.80411 / 46.4 | element 7 |
| 13 | -519.733 | 46.0945 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.356 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.15, like the distance of the image.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
