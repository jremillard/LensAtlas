# Zoom lens, 14 elements, 0.301 to 2.232 mm, f/1.8

- lens: US4110005A/table-d-objective
- source: US4110005A
- example: Table D, objective without attachment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.301 to 2.232
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Wide-angle attachment for
varifocal objective". It has 14 elements with spherical surfaces only. The focal length is 0.301 to
2.232 mm at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.075 behind surface 18, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d7 | d12 | d14 | d26 |
|---|---|---|---|---|---|
| 1 | 0.301 | 0.034 | 1.173 | 0.019 | 0.5364296 |
| 2 | 1.006 | 0.826 | 0.224 | 0.175 | 0.5370307 |
| 3 | 2.232 | 1.117 | 0.089 | 0.02 | 0.5377929 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.279 | 0.084 | 1.805 / 25.4 | element 1 |
| 2 | 1.67 | 0.276 | 1.62 / 60.3 | element 2 |
| 3 | infinity | 0.004 | air |  |
| 4 | 2.339 | 0.109 | 1.658 / 50.9 | element 3 |
| 5 | 4.292 | 0.004 | air |  |
| 6 | 1.597 | 0.213 | 1.658 / 50.9 | element 4 |
| 7 | 7.433 | d7 | air |  |
| 8 | 5.201 | 0.038 | 1.691 / 54.7 | element 5 |
| 9 | 0.439 | 0.171 | air |  |
| 10 | -0.749 | 0.038 | 1.62 / 60.3 | element 6 |
| 11 | 0.638 | 0.113 | 1.805 / 25.4 | element 7 |
| 12 | 13.065 | d12 | air |  |
| 13 | -0.727 | 0.042 | 1.784 / 43.9 | element 8 |
| 14 | -1.845 | d14 | air |  |
| 15 | 1.173 | 0.1 | 1.691 / 54.7 | element 9 |
| 16 | -1.462 | 0.038 | air |  |
| 17 | infinity | 0.209 | 1.517 / 64.2 | element 10 |
| 18 | infinity | 0.159 | air |  |
| 19 | 1.833 | 0.088 | 1.744 / 44.8 | element 11 |
| 20 | -2.661 | 0.021 | air |  |
| 21 | 0.62 | 0.1 | 1.744 / 44.8 | element 12 |
| 22 | infinity | 0.031 | air |  |
| 23 | -0.826 | 0.292 | 1.847 / 23.8 | element 13 |
| 24 | 0.481 | 0.05 | air |  |
| 25 | 1.481 | 0.196 | 1.735 / 41.6 | element 14 |
| 26 | -0.479 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.301 | mm | 0.0012 | printed | Table D, objective without attachment in text.md |
| f_2 | focal length | position 2 | 1.006 | mm | 0.00402 | printed | Table D, objective without attachment in text.md |
| f_3 | focal length | position 3 | 2.232 | mm | 0.00893 | printed | Table D, objective without attachment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a middle focal length of 1.
- The calculated focal lengths are about 2 % shorter than printed (0.295, 0.986 and 2.182).
- The Abbe number of lens L5 is printed as 5.9; 50.9 is used, as for lens L6 of the same glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_1`, `f_2`, `f_3` (calculated 0.29499, 0.985728 and 2.18177): the reason is
  given in the notes above.
