# Endoscope objective, 6 elements, 1 mm, f/3.03

- lens: US4806001A/embodiment-21
- source: US4806001A
- example: Embodiment 21, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.03
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.03, with a half field of 70
degrees.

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
- Half field: 70.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6068 | 0.4458 | 1.883 / 40.78 | element 1 |
| 2 | 1.2801 | 2.0273 | air | asphere |
| 3 | 3.6331 | 0.7592 | 1.72342 / 37.95 | element 2 |
| 4 | -5.0124 | 0.0049 | air |  |
| 5 | infinity | 0.1026 | air | stop |
| 6 | 7.4259 | 0.8539 | 1.6583 / 57.33 | element 3 |
| 7 | -1.1844 | 0.3566 | 1.80518 / 25.43 | element 4 |
| 8 | -1.7581 | 0.3181 | air |  |
| 9 | -1.2303 | 0.2675 | 1.84666 / 23.78 | element 5 |
| 10 | -1.6302 | 0.1337 | air |  |
| 11 | 50.6667 | 0.6241 | 1.51633 / 64.15 | element 6 |
| 12 | -2.1201 | 0.8985 | air | asphere |
| 13 | infinity | 0.4458 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.079013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 6.1335E-02 | -3.9851E-02 |
| 12 | 0 | 1.0463E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 21 in text.md |
| bf | paraxial focus from the last surface with power |  | 3.957 | mm | 0.0158 | printed | lens table of Embodiment 21 in text.md |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.4229 | mm | 0.0285 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.26529). The
  patent means something else, or the number was misread.
