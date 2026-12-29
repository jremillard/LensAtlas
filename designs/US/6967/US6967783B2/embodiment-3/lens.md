# Zoom lens, 5 elements, 100 to 280 mm, f/3.14 to 4.8

- lens: US6967783B2/embodiment-3
- source: US6967783B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 280
- f_number: 3.14 to 4.8
- half_field_deg: 32.2 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 100 to 280 mm at f/3.14 to 4.8, with a half field of 32.2 to
12.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 3.14 | 32.2 | 387.54 | 232.6772 |
| 2 | 280 | 4.8 | 12.4 | 28.5 | 415.7985 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2238.588 | 29.66 | 1.50842 / 56.3 | element 1, asphere |
| 2 | 81.523 | 85.84 | air | asphere |
| 3 | 161.43 | 29.66 | 1.74077 / 27.8 | element 2 |
| 4 | 211.873 | d4 | air |  |
| 5 | infinity | 42.57 | air | stop |
| 6 | 113.777 | 45.37 | 1.50842 / 56.3 | element 3, asphere |
| 7 | -527.853 | 28.61 | air | asphere |
| 8 | infinity | 18.67 | 1.834 / 37.1 | element 4 |
| 9 | 89.055 | 62.81 | 1.48749 / 70.4 | element 5 |
| 10 | -183.9 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3265017 | 1.108616E-08 | -4.311875E-13 | 4.325617E-18 | 1.016506E-23 |
| 2 | -1.3330598 | 1.781621E-07 | 6.861265E-13 | 3.116119E-19 | 8.56317E-26 |
| 6 | 0.1215964 | -3.632382E-08 | -3.762618E-13 | -5.284419E-17 | 1.366602E-21 |
| 7 | -3.8841543 | 7.528045E-08 | 2.05134E-12 | 5.079908E-17 | 2.216854E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 280 | mm | 1.12 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 232.65 | mm | 0.931 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 416.35 | mm | 1.67 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 278.872). The
  patent prints spaces for this position that do not give them.
