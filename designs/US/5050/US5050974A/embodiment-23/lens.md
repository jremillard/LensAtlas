# Endoscope objective, 7 elements, 1 mm, f/4.03

- lens: US5050974A/embodiment-23
- source: US5050974A
- example: Embodiment 23, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.03
- half_field_deg: 60.27
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 3 aspheric surfaces. The focal length is 1 mm at f/4.03, with a half field of
60.27 degrees.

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
- Half field: 60.275 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8935 | 0.3446 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.6525 | 0.317 | air |  |
| 3 | -13.5877 | 0.3653 | 1.84666 / 23.78 | element 2 |
| 4 | -1.5462 | 0.0689 | air |  |
| 5 | infinity | 0.0689 | air | stop |
| 6 | -1.3756 | 0.2068 | 1.80518 / 25.43 | element 3 |
| 7 | 2.5197 | 0.7236 | 1.51633 / 64.15 | element 4 |
| 8 | -0.87 | 0.0689 | air |  |
| 9 | 5.4855 | 0.1792 | 1.84666 / 23.78 | element 5, asphere |
| 10 | 1.8708 | 0.9304 | 1.51633 / 64.15 | element 6 |
| 11 | -1.7408 | 0.1203 | air |  |
| 12 | infinity | 0.2757 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4824 | 1.52 / 74 |  |
| 14 | infinity | 0.2757 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.2117 | air |  |
| 16 | 2.3721 | 0.8012 | 1.51633 / 64.15 | element 7, asphere |
| 17 | 20.6589 | 0.3086 | air |  |
| 18 | infinity | 1.2888 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2757 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.134634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.0301E-01 | -7.65E-02 | 1.2298E-02 |
| 9 | 0 | -1.4962E-02 | -1.2839E-02 | 0 |
| 16 | 0 | -1.4686E-02 | 1.0545E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |
| ih | image height of the chief ray, magnitude | 60.275 deg | 1.1371 | mm | 0.0227 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 1.16079). The
  patent means something else, or the number was misread.
