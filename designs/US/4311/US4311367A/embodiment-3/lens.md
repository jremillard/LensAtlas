# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4311367A/embodiment-3
- source: US4311367A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10.97 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.61 | 8.33 | 1.5168 / 64.2 | element 1 |
| 2 | 48.89 | 35.56 | air |  |
| 3 | 75 | 13.89 | 1.80279 / 46.8 | element 2 |
| 4 | -277.78 | 21.94 | air |  |
| 5 | -65.56 | 6.39 | 1.74 / 28.2 | element 3 |
| 6 | 126.1 | 2.33 | air |  |
| 7 | -213.89 | 9.53 | 1.62041 / 60.3 | element 4 |
| 8 | -52.78 | 10.555 | air |  |
| 9 | -833.33 | 6.67 | 1.713 / 53.9 | element 5 |
| 10 | -125 | 0.28 | air |  |
| 11 | -1250 | 6.67 | 1.67025 / 57.5 | element 6 |
| 12 | -203.46 | 102.829286 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 102.83 | mm | 0.411 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- For focusing at a magnification of 1/40 the space d8 becomes 7.958.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the positive lens L2 and the hollow lens L3. The middle of
  the space is taken.
