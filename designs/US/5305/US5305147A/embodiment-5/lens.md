# Eyepiece, 4 elements, 1 mm, f/2

- lens: US5305147A/embodiment-5
- source: US5305147A
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.7832 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.094.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0383 | air |  |
| 3 | infinity | 0.1278 | air | stop |
| 4 | 0.5754 | 0.3022 | 1.6516 / 58.52 | element 1, asphere |
| 5 | -0.9433 | 0.0271 | air |  |
| 6 | -0.7932 | 0.1897 | 1.72342 / 37.95 | element 2 |
| 7 | 0.5357 | 0.1856 | air |  |
| 8 | 0.7151 | 0.181 | 1.6425 / 58.37 | element 3, asphere |
| 9 | -0.3711 | 0.3834 | 1.53256 / 45.91 | element 4 |
| 10 | -1.1241 | 0.1917 | air |  |
| 11 | infinity | 0.1278 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.0640264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -8.3406E-02 | -7.1059E-01 | 0 |
| 8 | 0 | -1.3175E+00 | -3.5536E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the fiber bundle; the printed object distance is on the eye side.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
