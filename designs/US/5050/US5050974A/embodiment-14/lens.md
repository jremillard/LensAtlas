# Endoscope objective, 7 elements, 1 mm, f/3.95

- lens: US5050974A/embodiment-14
- source: US5050974A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.95
- half_field_deg: 66.55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/3.95, with a half
field of 66.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.549 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3038 | 1.883 / 40.78 | element 1 |
| 2 | 0.5711 | 0.2248 | air |  |
| 3 | 2.9769 | 0.322 | 1.84666 / 23.78 | element 2 |
| 4 | -1.1896 | 0.0608 | air |  |
| 5 | infinity | 0.0608 | air | stop |
| 6 | -1.2284 | 0.1823 | 1.80518 / 25.43 | element 3 |
| 7 | 1.6768 | 0.6379 | 1.51633 / 64.15 | element 4 |
| 8 | -0.7874 | 0.0608 | air |  |
| 9 | 5.5207 | 0.158 | 1.84666 / 23.78 | element 5 |
| 10 | 1.7339 | 0.8202 | 1.51633 / 64.15 | element 6 |
| 11 | -1.7339 | 0.1276 | air |  |
| 12 | infinity | 0.243 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4253 | 1.52 / 74 |  |
| 14 | infinity | 0.4192 | air |  |
| 15 | 2.2345 | 0.6987 | 1.51603 / 64.15 | element 7 |
| 16 | 19.8755 | 0.0425 | air |  |
| 17 | infinity | 0.243 | 1.51633 / 64.15 |  |
| 18 | infinity | 0.243 | air |  |
| 19 | infinity | 0.9118 | 1.54869 / 45.55 |  |
| 20 | infinity | 0.243 | 1.51633 / 64.15 |  |
| 21 | infinity | -0.152693 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |
| ih | image height of the chief ray, magnitude | 66.549 deg | 1.0024 | mm | 0.02 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 3 is 23.78, not 83.78. The patent prints
  83.78. The other lenses of this patent print 23.78 for the same index. Of 2368 patents in
  LensAtlas with this index, 2365 print an Abbe number within 0.25 of 23.78. The focus for blue and
  red light (486 and 656 nm) then differs by 3 % of the focal length instead of 9.3 %.
