# Wide-angle lens, 6 elements, 1 mm, f/3.37

- lens: US4674844A/embodiment-6
- source: US4674844A
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.37
- half_field_deg: 49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/3.37, with a
half field of 49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2753 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7513 | 1.4662 | air |  |
| 3 | 2.3609 | 0.5507 | 1.5927 / 35.29 | element 2 |
| 4 | -1.0953 | 0.2203 | 1.834 / 37.16 | element 3 |
| 5 | -2.7689 | 0.0551 | air |  |
| 6 | infinity | 0.0551 | air | stop |
| 7 | 2.394 | 0.6057 | 1.62041 / 60.27 | element 4 |
| 8 | -0.5884 | 0.2203 | 1.80518 / 25.43 | element 5 |
| 9 | -1.1177 | 0.8941 | air |  |
| 10 | -0.6526 | 0.2753 | 1.84666 / 23.88 | element 6 |
| 11 | -0.9566 | 0.670087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 5.8567E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 49.0 deg | 1.0969 | mm | 0.0219 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first surface is plane at the center and aspheric. The patent writes it as x = E y⁴ + F y⁶
  with E = 0.58567 x 10^-1 and no F.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.798695). The
  patent means something else, or the number was misread.
