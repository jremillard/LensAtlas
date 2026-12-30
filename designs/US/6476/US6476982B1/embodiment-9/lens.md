# Camera lens, 4 elements, 5.58 mm, f/2.85

- lens: US6476982B1/embodiment-9
- source: US6476982B1
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 2.85
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Casio Computer Co., Ltd. from the patent "Photographing lens system". It has 4
elements and 3 aspheric surfaces. The focal length is 5.58 mm at f/2.85, with a half field of 31.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.455 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.704 | 1.27 | 1.835 / 42.98 | element 1 |
| 2 | -3.704 | 0.67 | 1.74077 / 27.76 | element 2 |
| 3 | 5.187 | 0.92 | air |  |
| 4 | -4.425 | 1.12 | 1.49241 / 57.93 | element 3 |
| 5 | -2.602 | 0.03 | air | asphere |
| 6 | 5.273 | 1.39 | 1.49241 / 57.93 | element 4, asphere |
| 7 | 3.315 | 0.6 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 1.00599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.24766 | -1.54545E-02 | 7.49114E-03 | -7.79269E-04 | 8.9513E-05 |
| 6 | -19.8308 | -1.13152E-02 | 3.3019E-03 | -4.27202E-04 | 1.20958E-05 |
| 7 | -0.738649 | -2.94761E-02 | 3.33723E-03 | -2.43027E-04 | 2.66214E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.93 | mm | 0.00772 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two planes in front of surface 1, the two faces of the aperture stop: one 0.9 in
  front of it, the other one 0.7 in front.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
