# Endoscope objective, 7 elements, 1 mm, f/5.21

- lens: US5005957A/embodiment-7
- source: US5005957A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.21
- half_field_deg: 33.84
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements and one aspheric surface. The focal length is 1 mm at f/5.21, with a
half field of 33.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.2393 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.835 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0924 | 1.769 / 64.15 |  |
| 2 | infinity | 0.0616 | air |  |
| 3 | 6.0741 | 0.4004 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.1232 | 1.58144 / 40.75 | element 2 |
| 5 | 0.3696 | 0.2464 | air |  |
| 6 | infinity | 0.7894 | 1.8061 / 40.95 |  |
| 7 | infinity | 2.0932 | 1.8061 / 40.95 | element 3, stop |
| 8 | -1.277 | 0.0924 | air |  |
| 9 | 3.0909 | 0.9239 | 1.60311 / 60.7 | element 4 |
| 10 | -0.9192 | 0.308 | 1.84666 / 23.88 | element 5 |
| 11 | -3.2067 | 0.8442 | air |  |
| 12 | -0.7998 | 0.308 | 1.58144 / 40.75 | element 6 |
| 13 | infinity | 0.7083 | 1.60311 / 60.7 | element 7 |
| 14 | -1.2141 | 0.91487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.3807E-01 | -1.3456E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Image height at the edge of the field: 0.6714.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
