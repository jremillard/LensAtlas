# Camera lens, 5 elements, 20.04 mm, f/4

- lens: US5251069A/example-10
- source: US5251069A
- example: Example 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 20.04
- f_number: 4
- half_field_deg: 24.2
- magnification: -0.168
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 5 elements
and one aspheric surface. The focal length is 20.04 mm at f/4, with a half field of 24.2 degrees. It
is used at a magnification of -0.168.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 134.3557 from surface 1.
- Stop: 0.22 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 3.26 | 1.48749 / 70.2 | element 1 |
| 2 | 4.746 | 2.58 | air |  |
| 3 | 11.113 | 1.96 | 1.804 / 46.6 | element 2 |
| 4 | -35.721 | 0.85 | air |  |
| 5 | -162.033 | 2.55 | 1.84666 / 23.9 | element 3 |
| 6 | 12.416 | 1.39 | air |  |
| 7 | -13.297 | 2.28 | 1.7725 / 49.6 | element 4 |
| 8 | -7.268 | 15.2 | air |  |
| 9 | 18.69 | 2 | 1.49176 / 57.4 | element 5, asphere |
| 10 | 13.737 | 2.83898 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0.1214 | -2.48877E-04 | 1.27657E-06 | -1.00934E-09 |
| 10 | -0.087 | -2.63181E-04 | 4.3894E-07 | -6.38612E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.04 | mm | 0.0802 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.168 but no object distance. The object distance and the
  last thickness are calculated from it.
