# Endoscope objective, 6 elements, 1 mm, f/8.15

- lens: US5005957A/embodiment-5
- source: US5005957A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8.15
- half_field_deg: 35.07
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/8.15, with a
half field of 35.07 degrees.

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
- Half field: 35.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2336 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1168 | air |  |
| 3 | 4.2913 | 1.0121 | 1.78472 / 25.71 | element 1, asphere |
| 4 | 0.4439 | 0.2336 | air |  |
| 5 | infinity | 1.5341 | 1.8061 / 40.95 |  |
| 6 | infinity | 1.5029 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.3094 | 0.1752 | air |  |
| 8 | 2.8898 | 1.0805 | 1.60311 / 60.7 | element 3 |
| 9 | -1.091 | 0.2336 | 1.84666 / 23.78 | element 4 |
| 10 | -3.1118 | 0.292 | air |  |
| 11 | -0.99 | 0.3504 | 1.84666 / 23.78 | element 5 |
| 12 | -9.4124 | 0.1577 | air |  |
| 13 | 2.7333 | 0.6366 | 1.6516 / 58.67 | element 6 |
| 14 | -2.7333 | 1.535954 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 5.9647E-02 | -6.1002E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 35.07 deg | 0.68 | mm | 0.0136 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
