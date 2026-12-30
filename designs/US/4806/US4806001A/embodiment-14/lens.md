# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4806001A/embodiment-14
- source: US4806001A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 60.42
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and one aspheric surface. The focal length is 1 mm at f/3, with a half field of 60.42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.416 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9125 | 0.3843 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.8298 | 0.9897 | air |  |
| 3 | infinity | 0.3843 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.1845 | air |  |
| 5 | 2.9048 | 0.538 | 1.72825 / 28.46 | element 2 |
| 6 | -2.9283 | 0.1313 | air |  |
| 7 | infinity | 0.291 | air | stop |
| 8 | 5.4055 | 0.701 | 1.58913 / 60.97 | element 3 |
| 9 | -0.938 | 0.3075 | 1.80518 / 25.43 | element 4 |
| 10 | -1.8953 | 0.2034 | air |  |
| 11 | 2.6198 | 0.538 | 1.6583 / 57.33 | element 5 |
| 12 | -11.3821 | 0.3328 | air |  |
| 13 | -1.2309 | 0.269 | 1.80518 / 25.43 | element 6 |
| 14 | -3.616 | 0.3714 | air |  |
| 15 | infinity | 0.7686 | 1.54869 / 45.55 |  |
| 16 | infinity | -0.082585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 2.2631E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.2267 for the height of the image at 60.416 degrees. The calculated height
  is 1.1877 for an object at infinity and 1.2325 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The patent calls surface 13 aspheric too, but prints only P = 1 for it and no other coefficient,
  so it is a sphere here. The nearly equal embodiment 16 has A4 = -1.2297E-02 there.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
