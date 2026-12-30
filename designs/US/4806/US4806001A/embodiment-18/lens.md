# Endoscope objective, 6 elements, 1 mm, f/3.01

- lens: US4806001A/embodiment-18
- source: US4806001A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.01
- half_field_deg: 64.79
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.01, with a half field of
64.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.791 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0922 | 0.3901 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.932 | 1.8376 | air |  |
| 3 | 1.9116 | 0.9886 | 1.713 / 53.84 | element 2 |
| 4 | -3.8101 | 0.0043 | air |  |
| 5 | infinity | 0.08 | air | stop |
| 6 | 2.9288 | 0.7605 | 1.51633 / 64.15 | element 3 |
| 7 | -0.7899 | 0.3121 | 1.80518 / 25.43 | element 4 |
| 8 | -1.3346 | 0.3051 | air |  |
| 9 | -1.0142 | 0.234 | 1.72825 / 28.46 | element 5 |
| 10 | -2.2485 | 0.0564 | air |  |
| 11 | 6.3079 | 0.5462 | 1.51633 / 64.15 | element 6 |
| 12 | -6.205 | 0.7803 | air | asphere |
| 13 | infinity | 0.3901 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.093522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | -1 | 1.286E-02 |
| 12 | 0 | 2.9866E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| bf | paraxial focus from the last surface with power |  | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 18 in text.md |
| ih | image height of the chief ray, magnitude | 64.791 deg | 1.2449 | mm | 0.0249 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.07688), `ih`
  (calculated 1.20617). The patent means something else, or the number was misread.
