# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4311367A/embodiment-7
- source: US4311367A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
28.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.085 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.78 | 5 | 1.51835 / 60.3 | element 1 |
| 2 | 48.61 | 33.89 | air |  |
| 3 | 73.33 | 17.22 | 1.74443 / 49.4 | element 2 |
| 4 | -249.72 | 24.17 | air |  |
| 5 | -59.44 | 8.61 | 1.74077 / 27.7 | element 3 |
| 6 | 142.78 | 3.47 | air |  |
| 7 | -172.22 | 9.44 | 1.713 / 53.9 | element 4 |
| 8 | -52.78 | 0.28 | air |  |
| 9 | 277.78 | 11.11 | 1.713 / 53.9 | element 5 |
| 10 | -97.22 | 0.28 | air |  |
| 11 | -125 | 3.89 | 1.713 / 53.9 | element 6 |
| 12 | -212.5 | 105.897965 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 105.89 | mm | 0.424 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- For focusing at a magnification of 1/40 the space d10 becomes 4.694.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the positive lens L2 and the hollow lens L3. The middle of
  the space is taken.
