# Endoscope objective, 7 elements, 1 mm, f/5.06

- lens: US5005957A/embodiment-9
- source: US5005957A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.06
- half_field_deg: 43.55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements and one aspheric surface. The focal length is 1 mm at f/5.06, with a
half field of 43.55 degrees.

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
- Half field: 43.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1185 | 1.769 / 64.15 |  |
| 2 | infinity | 0.079 | air |  |
| 3 | -56.3732 | 0.5136 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.158 | 1.58144 / 40.75 | element 2 |
| 5 | 0.4741 | 0.3161 | air |  |
| 6 | infinity | 1.0124 | 1.8061 / 40.95 |  |
| 7 | infinity | 2.6857 | 1.8061 / 40.95 | element 3, stop |
| 8 | -1.7177 | 0.1185 | air |  |
| 9 | 2.9925 | 1.1853 | 1.603 / 65.48 | element 4 |
| 10 | -1.3612 | 0.3951 | 1.84666 / 23.88 | element 5 |
| 11 | -3.8561 | 0.697 | air |  |
| 12 | -1.1928 | 0.3951 | 1.5927 / 35.29 | element 6 |
| 13 | infinity | 0.9087 | 1.51728 / 69.56 | element 7 |
| 14 | -1.6083 | 1.095748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.1335E-01 | -3.8725E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 43.55 deg | 0.8613 | mm | 0.0172 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
